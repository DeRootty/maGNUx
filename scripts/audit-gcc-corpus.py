#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Verificación estructural reproducible de la cola GCC, no certificación bilingüe."""
import collections
import json
import re
import subprocess
import sys
from pathlib import Path

EXPORT = "4e751e8eff013d1260be22681d93c4a4f91bede3"
MANUAL = Path("docs/laboratorios/gentoo/aula-gcc/manual")
MARKER = r"(opindex|atindex|cindex|findex|vindex|kindex|pindex|tindex)"
EXPECTED = [f"{i:04d}" for i in range(1, 384)]


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8")


def source_markers(content):
    return collections.Counter(
        (m.group(1), m.group(2).strip())
        for m in re.finditer(r"^@" + MARKER + r"[ \t]+(.+)$", content, re.M))


def markdown_markers(content):
    found = collections.Counter()
    for comment in re.findall(r"<!--(.*?)-->", content, re.S):
        for line in comment.splitlines():
            for part in re.split(r";\s*(?=@?(?:[a-z]+index|node|menu)\b)", line):
                m = re.fullmatch(r"\s*@?" + MARKER + r"\s+(.+?)\s*", part)
                if m:
                    found[m.group(1), m.group(2)] += 1
    return found


def main():
    report = {"export_commit": EXPORT, "master_revision": git("rev-parse", "HEAD").strip(),
              "structural_issues": [], "marker_candidates": [], "blocks": []}
    issues = report["structural_issues"]
    rows = {}
    seen = []
    for row in re.finditer(r"^\| (\d{4}) \| (.*?) \| (.*?) \| (.*?) \|$",
                           (MANUAL / "registro-bloques.md").read_text(encoding="utf-8"), re.M):
        ident, meta, dest, state = row.groups()
        seen.append(ident)
        if ident in rows:
            issues.append({"block": ident, "kind": "duplicate_row"})
        rows[ident] = (meta, dest, state)
    if seen != EXPECTED:
        issues.append({"kind": "registry_sequence", "count": len(seen),
                       "missing": sorted(set(EXPECTED)-set(seen))})
    exports = {}
    for path in git("ls-tree", "-r", "--name-only", EXPORT).splitlines():
        m = re.search(r"/(\d{4})-[^/]+\.texi$", path)
        if m:
            ident = m.group(1)
            if ident in exports:
                issues.append({"block": ident, "kind": "duplicate_export"})
            exports[ident] = path
    if sorted(exports) != EXPECTED:
        issues.append({"kind": "export_sequence", "count": len(exports),
                       "missing": sorted(set(EXPECTED)-set(exports))})
    source_by_dest = collections.defaultdict(collections.Counter)
    source_counts = collections.Counter()
    for ident in EXPECTED:
        if ident not in rows or ident not in exports:
            continue
        meta, dest, state = rows[ident]
        fragment = git("show", EXPORT + ":" + exports[ident])
        lines = fragment.splitlines()
        head = re.fullmatch(r"@c GCC 16\.1\.0 \| BLOQUE (\d{4}) \| .*", lines[0])
        src = re.fullmatch(r"@c Fuente: (.*?) \| blob: ([0-9a-f]{40})", lines[1])
        rng = re.fullmatch(r"@c Lineas originales: (\d+)-(\d+) \(inclusive\)", lines[2])
        reg = re.fullmatch(r"([^,]+), (\d+)[–-](\d+), blob ([0-9a-f]{40})", meta)
        target = re.search(r"\]\(([^)#]+)(?:#[^)]*)?\)", dest)
        if not (head and src and rng and reg and target):
            issues.append({"block": ident, "kind": "metadata_parse"})
            continue
        path, blob = src.groups()
        lo, hi = map(int, rng.groups())
        wanted = (Path(path).name, str(lo), str(hi), blob)
        if head.group(1) != ident or reg.groups() != wanted:
            issues.append({"block": ident, "kind": "metadata_mismatch",
                           "export": wanted, "registry": reg.groups()})
        if len(lines[4:]) != hi - lo + 1:
            issues.append({"block": ident, "kind": "interval_length",
                           "expected": hi-lo+1, "actual": len(lines[4:])})
        file = target.group(1)
        if not (MANUAL / file).is_file():
            issues.append({"block": ident, "kind": "destination_missing", "file": file})
        markers = source_markers("\n".join(lines[4:]))
        source_by_dest[file].update(markers)
        source_counts.update(markers)
        report["blocks"].append({"id": ident, "source": path, "blob": blob,
                                 "start": lo, "end": hi, "destination": file,
                                 "explicit_marker_occurrences": sum(markers.values())})
    for file, markers in sorted(source_by_dest.items()):
        path = MANUAL / file
        if not path.is_file():
            continue
        recovered = markdown_markers(path.read_text(encoding="utf-8"))
        missing = markers - recovered
        extra = recovered - markers
        # Candidates only: exact matching does not expand Texinfo conditionals,
        # macros, aliases or implicit entries and does not infer a translation.
        report["marker_candidates"].append({
            "destination": file, "source_occurrences": sum(markers.values()),
            "markdown_occurrences": sum(recovered.values()),
            "source_not_matched": [{"kind": k, "key": v, "count": n}
                                   for (k,v), n in sorted(missing.items())],
            "markdown_not_matched": [{"kind": k, "key": v, "count": n}
                                     for (k,v), n in sorted(extra.items())]})
    report["summary"] = {
        "registry_rows": len(seen), "export_fragments": len(exports),
        "checked_blocks": len(report["blocks"]), "structural_issues": len(issues),
        "source_explicit_marker_occurrences": sum(source_counts.values()),
        "marker_source_candidates": sum(sum(x["count"] for x in d["source_not_matched"])
                                        for d in report["marker_candidates"]),
        "marker_markdown_candidates": sum(sum(x["count"] for x in d["markdown_not_matched"])
                                          for d in report["marker_candidates"]),
        "scope": "383 export fragments only; no bilingual certification or complete Texinfo expansion"
    }
    Path("gcc-corpus-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n",
                                           encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, indent=2))
    for issue in issues:
        print(json.dumps(issue, ensure_ascii=False))
    if report["summary"]["marker_source_candidates"] + report["summary"]["marker_markdown_candidates"] <= 20:
        for candidate in report["marker_candidates"]:
            if candidate["source_not_matched"] or candidate["markdown_not_matched"]:
                print(json.dumps(candidate, ensure_ascii=False))
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
