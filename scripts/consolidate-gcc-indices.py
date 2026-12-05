#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Concordancia con los tres índices HTML oficiales de GCC 16.1.0.
No traduce ni inventa claves; conserva cada fila y su enlace original.
"""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

BASE = "https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/"
REPO = "https://github.com/DeRootty/maGNUx/blob/"
MANUAL = Path("docs/laboratorios/gentoo/aula-gcc/manual")
OUT = MANUAL / "indices-html"
REFERENCE = "9e294f9222497d086843c551e1dc96ea2c2ad491"
KINDS = [
    ("opciones", "Índice de opciones", "Option-Index.html", 800),
    ("atributos", "Índice de atributos GNU", "Attribute-Index.html", 600),
    ("conceptos", "Índice de conceptos y símbolos", "Concept-and-Symbol-Index.html", 800),
]
ANNEXES = {
    "Funding-Free-Software.html": "financiacion-informativa.md",
    "Funding.html": "financiacion-informativa.md",
    "GNU-Project.html": "proyecto-gnu.md",
    "Copying.html": "gpl-informativa.md",
    "GNU-General-Public-License.html": "gpl-informativa.md",
    "GNU-Free-Documentation-License.html": "gfdl-informativa.md",
    "Contributors.html": "colaboradores.md",
    "index.html": "introduccion-general.md",
    "Top.html": "introduccion-general.md",
    "Indices.html": "indices.md",
    "Option-Index.html": "indices.md",
    "Attribute-Index.html": "indices.md",
    "Concept-and-Symbol-Index.html": "indices.md",
}
ANNEX_LABELS = {
    "funding free software": "financiacion-informativa.md",
    "the gnu project and gnu/linux": "proyecto-gnu.md",
    "gnu general public license": "gpl-informativa.md",
    "gnu free documentation license": "gfdl-informativa.md",
    "contributors to gcc": "colaboradores.md",
    "contributors": "colaboradores.md",
    "introduction": "introduccion-general.md",
    "top": "introduccion-general.md",
}
SOURCES = {}

def normalize(s):
    return " ".join(s.split())

def fetch(name):
    url = urljoin(BASE, name)
    req = Request(url, headers={"User-Agent": "maGNUx-index-concordance/1.0"})
    with urlopen(req, timeout=60) as res:
        raw = res.read()
        if not res.geturl().startswith(BASE):
            raise RuntimeError("redirect outside pinned version: " + res.geturl())
    soup = BeautifulSoup(raw, "html.parser")
    SOURCES[name] = {"url": url, "sha256": hashlib.sha256(raw).hexdigest(),
                     "bytes": len(raw), "title": normalize(soup.title.get_text()) if soup.title else ""}
    return soup

def basename(href):
    return unquote(urlsplit(urljoin(BASE, href)).path.rsplit("/", 1)[-1])

def number_of(s):
    m = re.match(r"^(\d+(?:\.\d+)*)\.?(?:\s|$)", normalize(s))
    return m.group(1) if m else None

def toc_maps(soup):
    by_page = collections.defaultdict(set)
    by_exact = {}
    by_label = collections.defaultdict(set)
    for a in soup.select("a[href]"):
        title = normalize(a.get_text())
        num = number_of(title)
        if not num:
            continue
        u = urlsplit(urljoin(BASE, a["href"]))
        if not u.geturl().startswith(BASE):
            continue
        file = basename(a["href"])
        frag = unquote(u.fragment)
        by_page[file].add(num)
        by_exact[(file, frag)] = num
        label = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", title)
        by_label[label].add(num)
    return by_page, by_exact, by_label

def get_number(href, label, maps):
    pages, exact, labels = maps
    u = urlsplit(urljoin(BASE, href))
    file, frag = basename(href), unquote(u.fragment)
    if (file, frag) in exact:
        return exact[file, frag]
    if len(pages.get(file, ())) == 1:
        return next(iter(pages[file]))
    if len(labels.get(label, ())) == 1:
        return next(iter(labels[label]))
    return None

def spanish_map():
    files = {}
    headings = collections.defaultdict(dict)
    nodes = collections.defaultdict(lambda: collections.defaultdict(list))
    for path in sorted(MANUAL.glob("*.md")):
        m = re.match(r"(\d\d)(?:-(\d\d))?-", path.name)
        if not m or int(m.group(1)) == 0:
            continue
        chapter = str(int(m.group(1)))
        prefix = chapter + "." + str(int(m.group(2))) if m.group(2) and chapter == "3" else chapter
        files[prefix] = path.name
        # Fixed source revision. Heading numbers only; no guessed anchors.
        data = subprocess.check_output(["git", "show", REFERENCE + ":" + path.as_posix()], text=True)
        lines = data.splitlines()
        for i, line in enumerate(lines, 1):
            # Original Texinfo nodes are retained inside Markdown comments.
            # Match only node declarations, not references or prose.
            node = re.search(r"(?:^\s*(?:<!--\s*)?|\s*;\s*)@?node[ \t]+(.+?)(?:\s*-->|;\s*|$)", line)
            if node:
                label = normalize(node.group(1).split(",")[0])
                if label:
                    # Prefer the following heading within a short distance,
                    # otherwise use the exact source line of the node.
                    pos, title = i, label
                    for j in range(i, min(i + 8, len(lines))):
                        if re.match(r"^#{1,6}\s+", lines[j]):
                            pos, title = j + 1, re.sub(r"^#{1,6}\s+", "", lines[j])
                            break
                        if re.search(r"^\s*(?:<!--\s*)?@?node\s+", lines[j]):
                            break
                    nodes[path.name][label.casefold()].append((pos, title))
            h = re.match(r"^#{1,6}\s+(.*)$", line)
            if h:
                num = number_of(h.group(1).strip("*"))
                if num and (num == prefix or num.startswith(prefix + ".")):
                    if num in headings[path.name]:
                        headings[path.name][num] = None
                    else:
                        headings[path.name][num] = (i, normalize(h.group(1)))
    return files, headings, nodes

def destination(num, href, label, local):
    files, headings, nodes = local
    if num:
        parts = num.split(".")
        prefix = ".".join(parts[:2]) if parts[0] == "3" and len(parts) >= 2 else parts[0]
        if prefix == "3":
            name = "03-introduccion.md"
        else:
            name = files.get(prefix)
        if not name:
            raise RuntimeError("no translated chapter for " + num)
        # A unique original node gives a more precise destination than
        # an unnumbered translated heading or a numeric ancestor.
        candidates = set(nodes[name].get(label.casefold(), []))
        if len(candidates) == 1:
            line, title = next(iter(candidates))
            return name, line, num, title, "node"
        for n in range(len(parts), 0, -1):
            k = ".".join(parts[:n])
            h = headings[name].get(k)
            if h:
                line, title = h
                return name, line, k, title, "section" if k == num else "parent"
        return name, None, prefix, name, "file"
    name = ANNEXES.get(basename(href)) or ANNEX_LABELS.get(label.lower())
    if not name:
        return None
    return name, None, None, name, "annex"

def read_rows(soup):
    rows = []
    for tr in soup.select("tr"):
        cells = tr.find_all("td", recursive=False)
        if not cells:
            continue
        entry = tr.select_one("td.index-entry a[href]")
        section = tr.select_one("td.index-section a[href]")
        if entry is None or section is None:
            # Older Texinfo layouts use two linked cells with an empty first cell.
            anchors = [td.find("a", href=True) for td in cells]
            anchors = [a for a in anchors if a is not None]
            if len(anchors) != 2:
                continue
            entry, section = anchors
        key = normalize(entry.get_text())
        label = normalize(section.get_text())
        if not key or not label:
            raise RuntimeError("empty index key/section")
        target = urljoin(BASE, entry["href"])
        sect = urljoin(BASE, section["href"])
        if not target.startswith(BASE) or not sect.startswith(BASE):
            raise RuntimeError("unexpected external index destination")
        rows.append({"key": key, "original": target,
                     "section_url": sect, "section_label": label})
    return rows

def md_code(s):
    n = max([len(x) for x in re.findall(r"\x60+", s)] + [0]) + 1
    d = chr(96) * n
    return d + (" " if s.startswith(chr(96)) else "") + s + (" " if s.endswith(chr(96)) else "") + d

def render_row(row):
    name = row["spanish_file"]
    label = "ES " + (row["section_number"] or row["spanish_number"] or "anexo")
    if row["mapping"] == "parent":
        label += " (apartado " + row["spanish_number"] + ")"
    elif row["mapping"] == "file":
        label += " (capítulo/sección)"
    if row["spanish_line"]:
        url = REPO + REFERENCE + "/" + (MANUAL / name).as_posix() + "?plain=1#L" + str(row["spanish_line"])
    else:
        url = "../" + name
    # Link to official section without fragment, so navigation audit does
    # not fetch a separate HTTP resource for each occurrence. Exact entry
    # URLs (including anchor) are retained verbatim in concordancia.json.
    en = row["section_url"].split("#", 1)[0]
    return "- " + md_code(row["key"]) + " — [" + label + "](" + url + ") · [EN](" + en + ")"

def main():
    toc = toc_maps(fetch("index.html"))
    local = spanish_map()
    all_rows = {}
    reports = {}
    OUT.mkdir(exist_ok=True)
    for kind, title, filename, size in KINDS:
        soup = fetch(filename)
        if title == "" or "Index" not in SOURCES[filename]["title"]:
            raise RuntimeError("unexpected index page title")
        rows = read_rows(soup)
        if len(rows) < {"opciones": 4000, "atributos": 400, "conceptos": 1200}[kind]:
            raise RuntimeError("index row count suspiciously small: " + kind + " " + str(len(rows)))
        missing = []
        for i, row in enumerate(rows, 1):
            num = get_number(row["section_url"], row["section_label"], toc)
            dest = destination(num, row["section_url"], row["section_label"], local)
            if not dest:
                missing.append(row)
                continue
            name, line, mapped_num, heading, mode = dest
            if not (MANUAL / name).is_file():
                raise RuntimeError("missing translation file: " + name)
            row.update(ordinal=i, section_number=num, spanish_file=name, spanish_line=line,
                       spanish_number=mapped_num, spanish_heading=heading, mapping=mode)
        if missing:
            print(json.dumps({"unmapped": missing[:100], "count": len(missing)}, ensure_ascii=False))
            raise RuntimeError("unmapped original rows: " + kind)
        counts = dict(collections.Counter(r["mapping"] for r in rows))
        all_rows[kind] = rows
        reports[kind] = {"occurrences": len(rows), "distinct_keys": len({r["key"] for r in rows}),
                         "mapping": counts, "source": filename}
        menu = [f"# {title} — concordancia con HTML oficial", "",
                "[Apéndice A](../indices.md) · [Índices oficiales de referencia](README.md) · [Índice original inglés](" + BASE + filename + ")", "",
                f"**{len(rows)} ocurrencias; {reports[kind]['distinct_keys']} claves textuales distintas.**",
                "", "Se conserva el orden de las filas de la edición oficial de GCC 16.1.0, incluidos los homónimos y las repeticiones. "
                "Las claves originales permiten localizar opciones, atributos y símbolos sin alterar su grafía. "
                "Cada destino ES identifica el apartado disponible más preciso; EN remite a la página original. "
                "Los enlaces exactos de las ocurrencias inglesas, con fragmento, se conservan en [concordancia.json](concordancia.json). "
                "No se certifica el texto español ni se finge una traducción de claves conceptuales.", "",
                "| Parte | Primera clave | Última clave | Ocurrencias |", "|---|---|---|---:|"]
        def cell(s):
            return s.replace("|", r"\|").replace("<", "&lt;").replace(">", "&gt;")
        for start in range(0, len(rows), size):
            chunk = rows[start:start+size]
            part = start // size + 1
            fn = f"{kind}-{part:02d}.md"
            menu.append(f"| [{part}]({fn}) | {cell(chunk[0]['key'])} | {cell(chunk[-1]['key'])} | {len(chunk)} |")
            text = [f"# {title} — parte {part}", "",
                    f"[Índice de {kind}]({kind}.md) · [Apéndice A](../indices.md)", "",
                    f"Filas oficiales {start+1}–{start+len(chunk)}. Claves originales; enlaces ES a revisión fija o documento vigente, EN a la sección original.", ""]
            text.extend(render_row(row) for row in chunk)
            (OUT / fn).write_text("\n".join(text)+"\n", encoding="utf-8")
        (OUT / (kind+".md")).write_text("\n".join(menu)+"\n", encoding="utf-8")
    payload = {"version": "16.1.0", "source_base": BASE, "spanish_revision": REFERENCE,
               "sources": SOURCES, "counts": reports, "indices": all_rows}
    (OUT / "concordancia.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    summary = {"version": "16.1.0", "sources": SOURCES, "counts": reports,
               "total": sum(r["occurrences"] for r in reports.values()),
               "sum_distinct_keys": sum(r["distinct_keys"] for r in reports.values()),
               "unmapped": 0}
    (OUT / "verificacion.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    readme = ["# Índices de GCC 16.1.0 — concordancia con la edición oficial", "",
              "[Apéndice A](../indices.md) · [Manual español](../README.md) · [Edición y licencia](../00-edicion-y-licencia.md)", "",
              "Concordancia completa de las filas de los tres índices HTML publicados por GNU para la versión exacta 16.1.0. "
              "Se preservan la grafía, orden, multiplicidad y destino original de cada entrada. "
              "La edición española es no oficial; copyright original © 1988–2026 Free Software Foundation, Inc., GFDL 1.3 o posterior, conforme al aviso original.", "",
              "| Índice | Ocurrencias HTML | Claves distintas | Apartado exacto ES | Nodo original ES | Apartado padre ES | Archivo ES | Anexo ES |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for kind, title, filename, _ in KINDS:
        r = reports[kind]
        c = r["mapping"]
        readme.append(f"| [{title}]({kind}.md) | {r['occurrences']} | {r['distinct_keys']} | {c.get('section',0)} | {c.get('node',0)} | {c.get('parent',0)} | {c.get('file',0)} | {c.get('annex',0)} |")
    readme += ["", f"**Total:** {summary['total']} filas, cero sin destino español de archivo. "
               f"{summary['sum_distinct_keys']} claves distintas sumadas por categoría.", "",
               "[Concordancia completa, incluidos enlaces exactos originales](concordancia.json) · [Evidencia de recuento y hashes SHA-256 de las cuatro páginas fuente](verificacion.json).", "",
               "La cobertura de filas del HTML no equivale a certificar la fidelidad de la prosa española, la traducción conceptual ni una equivalencia de anclas uno a uno. "
               "Los enlaces ES indican el apartado exacto cuando existe un nodo original único o un encabezado numerado inequívoco; cuando no existe, el apartado padre, archivo o anexo. "
               "No se presupone que una fila HTML sea equivalente a una sola instrucción de índice Texinfo.", "",
               "La [concordancia literal anterior](../indice-opciones.md) y el [suplemento de marcadores explícitos](../indices-suplemento.md) permanecen como patrimonio documental independiente. "
               "Los recuentos de ambos planos no se suman.", "",
               "Fuentes oficiales: " + " · ".join(f"[{title}]({BASE+file})" for _,title,file,_ in KINDS) + "."]
    (OUT / "README.md").write_text("\n".join(readme)+"\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
