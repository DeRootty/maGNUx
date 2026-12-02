#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Auditoría de navegación: Git, Markdown, HTML, anclas y HTTP.
Salida JSON completa; los destinos inciertos no se declaran válidos.
"""
import argparse
import collections
import concurrent.futures
import html
import json
import os
import posixpath
import re
import subprocess
import sys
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


def http_check(url):
    p = urlsplit(url)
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
            own = False
            if u.scheme in {"http", "https"} or u.netloc:
                if not u.scheme and u.netloc:
                    u = u._replace(scheme="https")
                url = urlunsplit(u)
                pieces = path.strip("/").split("/")
                host = (u.hostname or "").lower()
                if host == "github.com" and len(pieces) >= 5 and "/".join(pieces[:2]).lower() == REPO and pieces[2] in {"blob", "tree"} and pieces[3] == "master":
                    path = "/" + "/".join(pieces[4:])
                    own = True
                elif host == "raw.githubusercontent.com" and len(pieces) >= 4 and "/".join(pieces[:2]).lower() == REPO and pieces[2] == "master":
                    path = "/" + "/".join(pieces[3:])
                    own = True
                if not own:
                    pending[url].append((source, line, href))
                    continue
                # Comprueba también HTTP de los enlaces absolutos actuales.
                pending[url].append((source, line, href))
            elif u.scheme:
                record(source, line, href, "scheme", "uncertain", "protocolo no HTTP")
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
