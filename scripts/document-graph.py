#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Construye y verifica el grafo navegable de todos los Markdown versionados."""
import argparse
import collections
import hashlib
import html
import importlib.util
import json
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

spec = importlib.util.spec_from_file_location("navigation_audit", Path(__file__).with_name("audit-navigation.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
ROOT = "README.md"
TREE = "TREE.md"
IMMUTABLE = {
    "docs/laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md":
        "bec1a5948580039500e97ad88715c1d47ac3d09b",
}
START = "<!-- magnux:navigation:start -->"
END = "<!-- magnux:navigation:end -->"
BLOCK = re.compile(r"\n*" + re.escape(START) + r"[\s\S]*?" + re.escape(END) + r"\n*", re.M)

def git(*args):
    return subprocess.check_output(["git", *args])

def read(root, p):
    return (root / p).read_text(encoding="utf-8-sig")

def relative(source, dest):
    return quote(posixpath.relpath(dest, posixpath.dirname(source) or "."), safe="/-._~")

def link(source, dest, label):
    return "[" + label.replace("[", r"\[").replace("]", r"\]") + "](" + relative(source, dest) + ")"

def md_dest(source, href, docs, indices):
    try:
        u = urlsplit(html.unescape(href))
    except ValueError:
        return None
    if u.scheme or u.netloc or not u.path:
        return None
    path = unquote(u.path)
    target = posixpath.normpath(path.lstrip("/") if path.startswith("/") else
                               posixpath.join(posixpath.dirname(source), path))
    if target == ".":
        target = ""
    if target in docs:
        return target
    return indices.get(target)

def graph(texts, indices):
    docs = set(texts)
    result = {}
    for p, content in texts.items():
        _, links = audit.parse_markdown(content)
        result[p] = {q for href, _ in links if (q := md_dest(p, href, docs, indices)) is not None and q != p}
    return result

def reachable(edges, start):
    seen, todo = set(), [start]
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        todo.extend(edges.get(p, set()) - seen)
    return seen

def parent_of(p, indices):
    if p == ROOT:
        return None
    d = posixpath.dirname(p)
    while True:
        index = indices.get(d)
        if index and index != p:
            return index
        if not d:
            return ROOT
        d = posixpath.dirname(d)

def inventory(root):
    paths = {}
    for item in git("ls-files", "-s", "-z").split(b"\0"):
        if not item:
            continue
        meta, name = item.split(b"\t", 1)
        mode, _, stage = meta.decode().split()
        if stage != "0":
            raise RuntimeError("unmerged path")
        paths[os.fsdecode(name)] = mode
    dirs = set()
    for path in paths:
        d = posixpath.dirname(path)
        while d:
            dirs.add(d)
            d = posixpath.dirname(d)
    return paths, dirs

def make_tree(paths, dirs, docs):
    children = collections.defaultdict(list)
    for p in set(paths) | dirs:
        children[posixpath.dirname(p)].append(p)
    def draw(d, prefix=""):
        lines = []
        values = sorted(children[d], key=lambda p: (p.casefold(), p))
        for i, p in enumerate(values):
            last = i == len(values)-1
            name = posixpath.basename(p)
            is_dir = p in dirs
            suffix = "/" if is_dir else " [submódulo]" if paths.get(p) == "160000" else ""
            lines.append(prefix + ("└── " if last else "├── ") + name + suffix)
            if is_dir:
                lines += draw(p, prefix + ("    " if last else "│   "))
        return lines
    subs = sum(mode == "160000" for mode in paths.values())
    digest = hashlib.sha256("\0".join(sorted(paths)).encode()).hexdigest()
    lines = ["# Árbol del repositorio maGNUx", "",
             "> [Inicio](README.md) · [Documentación](docs/README.md) · [Manifiesto](docs/manifesto/README.md) · [Política de navegación](docs/NAVIGATION.md)", "",
             "**Inventario generado de las rutas versionadas.** " +
             f"{len(paths)+len(dirs)} entradas: {len(paths)-subs} archivos, {len(dirs)} directorios y {subs} submódulos. "
             f"{len(docs)} documentos Markdown (sin distinguir mayúsculas). SHA-256 de rutas ordenadas: `{digest}`.", "",
             "No incluye directorios vacíos, archivos sin versionar ni otras ramas. Se regenera con `python3 scripts/document-graph.py --apply`; "
             "la auditoría comprueba que el árbol y las relaciones no queden desactualizados.", "",
             "[Explorador GitHub](https://github.com/DeRootty/maGNUx/tree/master) · [API Git recursiva](https://api.github.com/repos/DeRootty/maGNUx/git/trees/master?recursive=1)", "",
             "## Inventario completo", "", "```text", ".", *draw(""), "```", "",
             "## Catálogo navegable de todos los documentos Markdown", "",
             "Cada entrada lleva al archivo vigente de esta revisión. La agrupación es por ruta física, no por autoridad conceptual. "
             "Los documentos históricos, experimentales y originales conservan su propio régimen y alcance.", ""]
    groups = collections.defaultdict(list)
    for p in docs:
        groups[posixpath.dirname(p)].append(p)
    for d, group in sorted(groups.items(), key=lambda x: (x[0].casefold(), x[0])):
        lines.extend(["### " + (d + "/" if d else "Raíz"), ""])
        for p in sorted(group, key=lambda x: (x.casefold(), x)):
            if p == TREE:
                lines.append("- `TREE.md` — este documento.")
            else:
                extra = " — original invariante, sin modificación; retorno mediante ruta de GitHub." if p in IMMUTABLE else ""
                lines.append("- " + link(TREE, p, posixpath.basename(p)) + extra)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    parser.add_argument("--output", default="document-graph.json")
    args = parser.parse_args()
    root = Path(git("rev-parse", "--show-toplevel").decode().strip())
    os.chdir(root)
    paths, dirs = inventory(root)
    docs = {p for p, mode in paths.items() if p.lower().endswith(".md") and mode in {"100644","100755"}}
    if not {ROOT,TREE} <= docs:
        raise RuntimeError("missing root index")
    indices = {}
    for p in sorted(docs, key=lambda p:(posixpath.basename(p)!="README.md",p)):
        if posixpath.basename(p).lower()=="readme.md":
            indices.setdefault(posixpath.dirname(p),p)
    for p, expected in IMMUTABLE.items():
        if p not in docs or git("hash-object", p).decode().strip() != expected:
            raise RuntimeError("original invariante alterado: "+p)
    original = {p:read(root,p) for p in docs}
    plain = {p:(BLOCK.sub("\n",c).rstrip()+"\n" if START in c and p not in IMMUTABLE else c)
             for p,c in original.items()}
    plain[TREE] = make_tree(paths, dirs, docs)
    parents = {p:parent_of(p,indices) for p in docs}
    # Regression: the inventory must be literal code, never autolinked
    # filenames; the separate catalogue must link every current Markdown.
    tokens = audit.MD.parse(plain[TREE])
    fences = [t for t in tokens if t.type == "fence" and t.info.strip() == "text"]
    if len(fences) != 1 or len(fences[0].content.splitlines()) != len(paths)+len(dirs)+1:
        raise RuntimeError("TREE.md: inventario no aislado en un único bloque de código")
    tree_urls = {href for href, _ in audit.parse_markdown(plain[TREE])[1]
                 if urlsplit(href).scheme in {"http", "https"}}
    allowed_tree_urls = {
        "https://github.com/DeRootty/maGNUx/tree/master",
        "https://api.github.com/repos/DeRootty/maGNUx/git/trees/master?recursive=1",
    }
    if tree_urls != allowed_tree_urls:
        raise RuntimeError("TREE.md: enlaces HTTP inesperados: " + repr(tree_urls ^ allowed_tree_urls))
    edges = graph(plain,indices)
    if edges[TREE] != docs - {TREE}:
        raise RuntimeError("TREE.md: catálogo Markdown incompleto")
    before = graph(original,indices)
    children = collections.defaultdict(list)
    for p,parent in parents.items():
        if parent:
            children[parent].append(p)
    desired = dict(plain)
    for p in sorted(docs):
        if p in IMMUTABLE:
            continue
        parts = []
        back = []
        if p != ROOT:
            if ROOT not in edges[p]:
                back.append(link(p,ROOT,"Inicio de maGNUx"))
            par = parents[p]
            if par != ROOT and par not in edges[p]:
                back.append(link(p,par,"Índice de sección"))
        if p == ROOT and TREE not in edges[p]:
            back.append(link(p,TREE,"Árbol y catálogo documental"))
        if back:
            parts.extend(["> Navegación: " + " · ".join(back),""])
        missing = sorted(set(children[p])-edges[p],key=lambda x:(x.casefold(),x))
        if missing:
            parts.extend(["**Documentos de esta sección**", ""])
            for q in missing:
                label = posixpath.relpath(q,posixpath.dirname(p) or ".")
                parts.append("- " + link(p,q,label))
            parts.append("")
        if parts:
            desired[p] = plain[p].rstrip() + "\n\n" + START + "\n\n" + "\n".join(parts).rstrip() + "\n\n" + END + "\n"
    actual = desired if args.apply else original
    changes = sorted(p for p in docs if desired[p] != original[p])
    if args.apply:
        for p in changes:
            (root/p).write_text(desired[p],encoding="utf-8")
    final = graph(actual,indices)
    incoming = collections.Counter(q for values in final.values() for q in values)
    visit = reachable(final,ROOT)
    reverse = {p:set() for p in docs}
    for p,links in final.items():
        for q in links:
            reverse[q].add(p)
    returns = reachable(reverse,ROOT)
    errors = []
    for p in sorted(docs):
        if p not in visit:
            errors.append({"file":p,"kind":"unreachable_from_root"})
        if p != ROOT and not incoming[p]:
            errors.append({"file":p,"kind":"orphan"})
        if p != ROOT and p not in IMMUTABLE:
            if ROOT not in final[p]:
                errors.append({"file":p,"kind":"missing_direct_root"})
            if parents[p] not in final[p]:
                errors.append({"file":p,"kind":"missing_parent_index"})
            if p not in returns:
                errors.append({"file":p,"kind":"cannot_return"})
        if p != ROOT and p not in final[parents[p]]:
            errors.append({"file":p,"kind":"missing_in_parent_index","parent":parents[p]})
    if args.check and changes:
        errors.append({"kind":"generated_navigation_stale","files":changes})
    report = {"revision":git("rev-parse","HEAD").decode().strip(),
              "markdown":len(docs),"reachable_before":len(reachable(before,ROOT)),
              "reachable_after":len(visit),"return_to_root":len(returns),
              "orphan_count":sum(p!=ROOT and not incoming[p] for p in docs),
              "edges":sum(map(len,final.values())),"modified_files":changes,
              "immutable_exceptions":IMMUTABLE,"errors":errors,
              "documents":[{"path":p,"parent":parents[p],"incoming":incoming[p],
                            "reachable":p in visit,"return":p in returns,
                            "immutable":p in IMMUTABLE} for p in sorted(docs)]}
    Path(args.output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in {"documents","modified_files"}},ensure_ascii=False,indent=2))
    print("modified_files:",len(changes))
    return 1 if errors else 0

if __name__=="__main__":
    sys.exit(main())
