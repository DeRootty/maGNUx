#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Auditoría de navegación: Git, Markdown, HTML, anclas y HTTP.
Salida JSON completa; los destinos inciertos no se declaran válidos.
"""
import argparse
import collections
import concurrent.futures
import functools
import html
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from markdown_it import MarkdownIt

REPO = "derootty/magnux"
MD = MarkdownIt("commonmark", {"html": True, "linkify": True}).enable(
    ["table", "strikethrough", "linkify"]
)
MAX_BODY = 4 * 1024 * 1024


class Tags(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for key in ("id", "name"):
            if d.get(key) and (key == "id" or tag == "a"):
                self.ids.add(d[key])
        for key in ("href", "src"):
            if d.get(key) and tag in {"a", "img", "source", "video", "audio", "iframe", "link"}:
                self.links.append(d[key])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def slug(value):
    return "".join(c for c in value.lower() if c in "_- " or
                   unicodedata.category(c)[0] in "LMN").replace(" ", "-")


def parse_markdown(content):
    # YAML front matter is metadata, not visible Markdown. Preserve line offsets.
    # Do not silently hide explicit URLs: only recognize a leading YAML block
    # with a mapping key; audit any explicit links separately if introduced.
    lines = content.splitlines(keepends=True)
    if len(lines) > 2 and lines[0].strip() == "---" and re.match(r"^[A-Za-z_][\w-]*:", lines[1]):
        closing = next((i for i in range(2, min(len(lines), 200))
                        if lines[i].strip() in {"---", "..."}), None)
        if closing is not None:
            # Front matter remains visible to the audit when it contains URL
            # schemes or Markdown links; avoid treating file-name metadata as prose.
            metadata = "".join(lines[1:closing])
            if not re.search(r"https?://|\]\(|mailto:", metadata):
                content = "\n" * (closing + 1) + "".join(lines[closing + 1:])
    tokens = MD.parse(content)
    ids, used, links = set(), set(), []
    parser = Tags()

    def visible(tokens):
        return "".join(t.content if t.type in {"text", "code_inline"} else
                       visible(t.children or []) if t.type == "image" else
                       " " if t.type in {"softbreak", "hardbreak"} else ""
                       for t in tokens)

    def visit(t, line):
        if t.type == "link_open":
            links.append((t.attrGet("href"), line))
        elif t.type == "image":
            links.append((t.attrGet("src"), line))
        elif t.type in {"html_inline", "html_block"}:
            h = Tags()
            h.feed(t.content)
            parser.ids.update(h.ids)
            links.extend((v, line) for v in h.links)
        for child in t.children or []:
            visit(child, line)

    for i, t in enumerate(tokens):
        if t.type == "heading_open" and i + 1 < len(tokens):
            base = slug(visible(tokens[i+1].children or []))
            ident, n = base, 0
            while ident in used:
                n += 1
                ident = f"{base}-{n}"
            used.add(ident)
            ids.add(ident)
        visit(t, t.map[0] + 1 if t.map else None)
    return ids | parser.ids, [(v, l) for v, l in links if v]


def anchor_present(ids, fragment):
    return fragment in ids or ("user-content-" + fragment) in ids or (
        fragment.startswith("user-content-") and fragment[13:] in ids
    )



class GitReferences:
    """Resolve links to this repository without using HTTP or assuming HEAD."""
    def __init__(self, root):
        self.root = root
        self.refs = {}
        self.objects = {}
        self.contents = {}
        self.anchors = {}

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root,
                                       stderr=subprocess.DEVNULL)

    def commit(self, ref):
        if ref not in self.refs:
            self.refs[ref] = None
            if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", ref)
                    or ".." in ref or "//" in ref):
                return None
            candidates = ([ref] if re.fullmatch(r"[0-9a-fA-F]{7,40}", ref)
                          else ["refs/remotes/origin/" + ref,
                                "refs/heads/" + ref, "refs/tags/" + ref])
            for candidate in candidates:
                try:
                    value = self.git("rev-parse", "--verify", "--end-of-options",
                                     candidate + "^{commit}").decode().strip()
                    self.refs[ref] = value
                    break
                except (subprocess.CalledProcessError, UnicodeError):
                    pass
        return self.refs[ref]

    def inspect(self, u):
        host = (u.hostname or "").lower()
        parts = unquote(u.path).strip("/").split("/")
        if len(parts) < 3 or "/".join(parts[:2]).lower() != REPO:
            return None
        mode = parts[2]
        if host == "github.com" and mode == "commit" and len(parts) == 4:
            sha = self.commit(parts[3])
            if not sha:
                return "uncertain", "commit no disponible localmente", parts[3]
            if u.fragment:
                return "uncertain", "ancla de página de commit no comprobada", sha
            return "ok", "commit Git disponible", sha
        if host == "raw.githubusercontent.com":
            mode, tail = "blob", parts[2:]
        elif host == "github.com" and mode in {"blob", "tree"}:
            tail = parts[3:]
        else:
            return None
        if mode == "tree" and tail:
            root_sha = self.commit("/".join(tail))
            if root_sha and not u.fragment:
                return "ok", "raíz de revisión Git verificada", root_sha
        if len(tail) < 2:
            return "uncertain", "referencia o ruta incompleta", u.path
        # Branches can contain slashes. Choose the longest available ref
        # that still leaves a path. Full SHA links are resolved directly.
        sha = None
        for n in range(len(tail) - 1, 0, -1):
            candidate = "/".join(tail[:n])
            sha = self.commit(candidate)
            if sha:
                target = "/".join(tail[n:])
                break
        if not sha:
            return "uncertain", "referencia Git no disponible localmente", u.path
        if any(p in {"", ".", ".."} for p in target.split("/")):
            return "broken", "ruta Git no válida", target
        key = (sha, target)
        spec = sha + ":" + target
        if key not in self.objects:
            try:
                self.objects[key] = self.git("cat-file", "-t", spec).decode().strip()
            except (subprocess.CalledProcessError, UnicodeError):
                self.objects[key] = None
        kind = self.objects[key]
        if kind != mode:
            return "broken", "ruta o tipo de objeto ausente en revisión Git", spec
        fragment = unquote(u.fragment)
        if not fragment:
            return "ok", "objeto Git verificado", spec
        if kind == "tree":
            target = next((target + "/" + name for name in
                           ("README.md", "readme.md", "README.MD")
                           if self.has_blob(sha, target + "/" + name)), None)
            if not target:
                return "uncertain", "ancla de directorio sin README comprobable", spec
            key, spec = (sha, target), sha + ":" + target
        try:
            if key not in self.contents:
                self.contents[key] = self.git("show", spec).decode("utf-8-sig")
            content = self.contents[key]
            if re.fullmatch(r"L\d+(?:-L?\d+)?", fragment):
                nums = [int(n) for n in re.findall(r"\d+", fragment)]
                good = nums == sorted(nums) and all(1 <= n <= len(content.splitlines()) for n in nums)
                return ("ok" if good else "broken"), "rango de líneas Git", spec
            if key not in self.anchors:
                if target.lower().endswith(".md"):
                    self.anchors[key] = parse_markdown(content)[0]
                elif target.lower().endswith((".html", ".htm")):
                    tags = Tags()
                    tags.feed(content)
                    self.anchors[key] = tags.ids
                else:
                    return "uncertain", "formato de ancla no comprobable", spec
            found = anchor_present(self.anchors[key], fragment)
            return ("ok" if found else "uncertain"), "ancla Git Markdown/HTML", spec
        except (subprocess.CalledProcessError, UnicodeError, ValueError):
            return "uncertain", "contenido Git no legible", spec

    def has_blob(self, sha, path):
        try:
            return self.git("cat-file", "-t", sha + ":" + path).strip() == b"blob"
        except subprocess.CalledProcessError:
            return False


@functools.lru_cache(maxsize=256)
def raw_line_count(url):
    req = Request(url, headers={"User-Agent": "maGNUx-navigation-audit/1.0", "Accept": "text/plain"})
    try:
        with urlopen(req, timeout=20) as res:
            data = res.read(MAX_BODY + 1)
            if res.status != 200 or len(data) > MAX_BODY:
                return None
            return len(data.decode("utf-8-sig").splitlines())
    except (HTTPError, URLError, TimeoutError, OSError, UnicodeError, ValueError):
        return None


def github_line_range(p):
    # Validate dynamic GitHub source anchors using the actual raw file.
    # Preserve the exact revision and path, including refs containing slashes.
    fragment = unquote(p.fragment)
    if p.hostname != "github.com" or not re.fullmatch(r"L\d+(?:-L?\d+)?", fragment):
        return None
    match = re.fullmatch(r"/([^/]+)/([^/]+)/blob/(.+)", p.path)
    if not match:
        return None
    raw = "https://raw.githubusercontent.com/" + "/".join(match.groups())
    count = raw_line_count(raw)
    if count is None:
        return None
    nums = [int(n) for n in re.findall(r"\d+", fragment)]
    good = nums == sorted(nums) and all(1 <= n <= count for n in nums)
    return ("ok" if good else "broken"), "rango de líneas verificado en fuente raw (" + str(count) + " líneas)", raw


def http_check(url):
    p = urlsplit(url)
    checked = github_line_range(p)
    if checked is not None:
        return checked
    fragment = unquote(p.fragment)
    base = urlunsplit(p._replace(fragment=""))
    try:
        req = Request(base, headers={"User-Agent": "maGNUx-navigation-audit/1.0", "Accept": "*/*"})
        with urlopen(req, timeout=12) as res:
            status = res.status
            final = res.geturl()
            if not 200 <= status < 300:
                return "uncertain", f"HTTP {status}", final
            if not fragment:
                return "ok", f"HTTP {status}", final
            if res.headers.get_content_type() not in {"text/html", "application/xhtml+xml"}:
                return "uncertain", "fragmento no HTML", final
            data = res.read(MAX_BODY + 1)
            if len(data) > MAX_BODY:
                return "uncertain", "HTML supera límite de lectura", final
            parser = Tags()
            parser.feed(data.decode(res.headers.get_content_charset() or "utf-8", errors="replace"))
            if anchor_present(parser.ids, fragment):
                return "ok", f"HTTP {status}, ancla presente", final
            return "uncertain", "HTTP correcto; ancla no localizada en HTML estático", final
    except HTTPError as exc:
        # Un 404/410 es evidencia del acceso realizado, no prueba universal
        # de que un recurso no exista bajo otra sesión o autenticación.
        return ("broken" if exc.code in {404, 410} else "uncertain",
                f"HTTP {exc.code}", exc.geturl())
    except (URLError, TimeoutError, OSError, ValueError, UnicodeError) as exc:
        return "uncertain", str(exc), ""


def audit(root, external):
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    files = set(os.fsdecode(p) for p in raw.split(b"\0") if p)
    dirs = {""}
    for path in files:
        d = posixpath.dirname(path)
        while d:
            dirs.add(d)
            d = posixpath.dirname(d)
    markdown = sorted(p for p in files if p.lower().endswith(".md"))
    parsed = {}
    results = []
    pending = collections.defaultdict(list)
    cache = {}
    gitrefs = GitReferences(root)

    def record(source, line, href, kind, status, detail, resolved=""):
        results.append(dict(source=source, line=line, href=href, kind=kind,
                            status=status, detail=detail, resolved=resolved))

    for p in markdown:
        try:
            parsed[p] = parse_markdown((root / p).read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, ValueError) as exc:
            record(p, None, "", "document", "uncertain", str(exc))

    for source, (_, links) in parsed.items():
        for href, line in links:
            try:
                u = urlsplit(html.unescape(href))
            except ValueError as exc:
                record(source, line, href, "uri", "broken", str(exc))
                continue
            fragment = unquote(u.fragment)
            path = unquote(u.path)
            if u.scheme in {"http", "https"} or u.netloc:
                if not u.scheme and u.netloc:
                    u = u._replace(scheme="https")
                checked = gitrefs.inspect(u)
                if checked is not None:
                    status, detail, resolved = checked
                    record(source, line, href, "git-ref", status, detail, resolved)
                    continue
                pending[urlunsplit(u)].append((source, line, href))
                continue
            elif u.scheme:
                if u.scheme == "mailto" and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", unquote(u.path)):
                    record(source, line, href, "scheme", "ok", "sintaxis mailto válida; entrega no comprobada")
                else:
                    record(source, line, href, "scheme", "uncertain", "protocolo no HTTP o sintaxis no comprobada")
                continue
            target = (posixpath.normpath(path.lstrip("/")) if path.startswith("/") else
                      posixpath.normpath(posixpath.join(posixpath.dirname(source), path))) if path else source
            if target == ".":
                target = ""
            if target not in files and target not in dirs:
                record(source, line, href, "internal", "broken", "destino no versionado (ruta exacta)", target)
                continue
            if not fragment:
                record(source, line, href, "internal", "ok", "destino versionado", target)
                continue
            if target in dirs:
                target = next((posixpath.join(target, n) for n in ("README.md", "readme.md", "README.MD")
                               if posixpath.join(target, n) in files), target)
            if target in parsed:
                found = anchor_present(parsed[target][0], fragment)
                if found:
                    record(source, line, href, "anchor", "ok", "ancla Markdown/HTML presente", target)
                    continue
            if target in files and re.fullmatch(r"L\d+(?:-L?\d+)?", fragment):
                try:
                    if target not in cache:
                        cache[target] = len((root / target).read_text(encoding="utf-8").splitlines())
                    numbers = [int(n) for n in re.findall(r"\d+", fragment)]
                    good = all(1 <= n <= cache[target] for n in numbers) and numbers == sorted(numbers)
                    record(source, line, href, "anchor", "ok" if good else "broken", "rango de líneas", target)
                except (OSError, UnicodeError) as exc:
                    record(source, line, href, "anchor", "uncertain", str(exc), target)
            elif target in parsed:
                record(source, line, href, "anchor", "broken", "ancla no localizada por el analizador", target)
            elif target.lower().endswith((".html", ".htm")) and target in files:
                try:
                    parser = Tags()
                    parser.feed((root / target).read_text(encoding="utf-8"))
                    found = anchor_present(parser.ids, fragment)
                    record(source, line, href, "anchor", "ok" if found else "uncertain", "ancla HTML estática", target)
                except (OSError, UnicodeError) as exc:
                    record(source, line, href, "anchor", "uncertain", str(exc), target)
            else:
                record(source, line, href, "anchor", "uncertain", "formato o ancla no comprobable", target)

    if external:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
            jobs = {executor.submit(http_check, url): url for url in pending}
            for job in concurrent.futures.as_completed(jobs):
                url = jobs[job]
                try:
                    status, detail, final = job.result()
                except Exception as exc:
                    status, detail, final = "uncertain", str(exc), ""
                for source, line, href in pending[url]:
                    record(source, line, href, "http", status, detail, final)
    else:
        for url, refs in pending.items():
            for source, line, href in refs:
                record(source, line, href, "http", "skipped", "HTTP no solicitado", url)

    results.sort(key=lambda r: (r["source"], r["line"] or 0, r["href"], r["kind"]))
    counts = collections.Counter((r["kind"], r["status"]) for r in results)
    summary = dict(markdown_total=len(markdown), markdown_parsed=len(parsed),
                   links_total=sum(len(v[1]) for v in parsed.values()),
                   external_unique=len(pending), external_requested=external,
                   counts={f"{kind}.{status}": n for (kind, status), n in sorted(counts.items())})
    return {"summary": summary, "results": results}


def selftest():
    src = "# Sección común\n# Sección común\n\n[ok][ref] [ancla](#sección-común-1)\n\n[ref]: other.md\n\n<a id=\"manual\"></a><a href=\"old.md\">x</a>\n\n![img](a.png)\n\n    [ignored](bad.md)\n\n| x |\n| --- |\n| [tabla](table.md) |\n\nhttps://example.org\n"
    ids, links = parse_markdown(src)
    assert {"sección-común", "sección-común-1", "manual"} <= ids, ids
    assert {"other.md", "#secci%C3%B3n-com%C3%BAn-1", "old.md", "a.png", "table.md", "https://example.org"} <= {u for u, _ in links}, links
    assert "bad.md" not in {u for u, _ in links}
    assert anchor_present({"user-content-test"}, "test")
    assert github_line_range(urlsplit("https://example.org/a#L1")) is None
    assert github_line_range(urlsplit("https://github.com/x/y/blob/main/a#section")) is None
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=root,
                                           stderr=subprocess.DEVNULL)
        git("init", "-b", "master")
        git("config", "user.email", "test@example.invalid")
        git("config", "user.name", "Audit Test")
        (root / "doc.md").write_text("# Ejemplo\n\ntexto\n", encoding="utf-8")
        git("add", "doc.md")
        git("commit", "-m", "fixture")
        sha = git("rev-parse", "HEAD").decode().strip()
        git("branch", "export/test")
        refs = GitReferences(root)
        prefix = "https://github.com/DeRootty/maGNUx/"
        assert refs.inspect(urlsplit(prefix + "blob/" + sha + "/doc.md?plain=1#L3"))[0] == "ok"
        assert refs.inspect(urlsplit(prefix + "blob/" + sha + "/doc.md#L4"))[0] == "broken"
        assert refs.inspect(urlsplit(prefix + "blob/export/test/doc.md#ejemplo"))[0] == "ok"
        assert refs.inspect(urlsplit(prefix + "blob/" + sha + "/missing.md"))[0] == "broken"
        assert refs.inspect(urlsplit(prefix + "blob/nonexistent/doc.md"))[0] == "uncertain"
        assert refs.inspect(urlsplit(prefix + "commit/" + sha))[0] == "ok"
        assert refs.inspect(urlsplit(prefix + "tree/export/test"))[0] == "ok"
        assert refs.inspect(urlsplit(prefix + "tree/" + sha))[0] == "ok"
        assert refs.inspect(urlsplit("https://example.org/doc.md")) is None
        assert refs.inspect(urlsplit("https://raw.githubusercontent.com/DeRootty/maGNUx/" + sha + "/doc.md"))[0] == "ok"
    _, meta_links = parse_markdown("---\ncontinuacion_de: \"volumen.md\"\n---\n\n[ok](other.md)\n")
    assert meta_links == [("other.md", 5)], meta_links
    print("Selftest OK")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true")
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--output", default="navigation-audit.json")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    report = audit(root, args.external)
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, indent=2))
    for result in report["results"]:
        if result["status"] in {"broken", "uncertain"}:
            print(json.dumps(result, ensure_ascii=False))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
            out.write("## Auditoría de navegación\n\n~~~json\n" + json.dumps(report["summary"], ensure_ascii=False, indent=2) + "\n~~~\n")
    if any(r["status"] == "broken" for r in report["results"]):
        return 1
    if any(r["status"] == "uncertain" for r in report["results"]):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
