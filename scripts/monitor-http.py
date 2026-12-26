#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""T-005: seguimiento de disponibilidad HTTP; no altera el auditor ni sus estados."""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

STATES = {"ok", "uncertain", "broken"}
EVIDENCE_TYPES = {
    "git-object", "man-pages-archive", "http-200",
    "fuente-corroborada-http-no-resuelto",
}
BASE_EVIDENCE = (
    "t005-linux-6.18.66-20261226.json", "t005-linux-7.3.10-20261226.json",
    "t005-man-pages-6.20-20261226.json", "t005-resto-20261226.json",
    "t005-diferencial-20261226.json",
)
ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    raw = path.read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_report(path):
    """Reject partial/contradictory artifacts; a skipped audit is not HTTP evidence."""
    data, digest = read_json(path)
    summary, rows = data["summary"], data["results"]
    require(summary["external_requested"] is True, "el artefacto no contiene un control HTTP")
    require(summary["markdown_total"] == summary["markdown_parsed"], "lectura Markdown incompleta")
    counts = collections.Counter(f'{r["kind"]}.{r["status"]}' for r in rows)
    require(dict(counts) == summary["counts"], "los registros no coinciden con el resumen")
    require(len(rows) == summary["links_total"], "número de ocurrencias incompleto")
    by_url = {}
    for r in rows:
        if r["kind"] != "http":
            continue
        url, state = r["href"], r["status"]
        require(isinstance(url, str) and url and state in STATES, "registro HTTP inválido")
        d = by_url.setdefault(url, {"estado": state, "ocurrencias": 0, "observaciones": collections.Counter()})
        require(d["estado"] == state, f"estados contradictorios para {url}")
        d["ocurrencias"] += 1
        d["observaciones"][r["detail"]] += 1
    http_total = sum(v["ocurrencias"] for v in by_url.values())
    require(0 <= summary["external_unique"] <= http_total, "inventario HTTP incompatible")
    require(bool(summary["external_unique"]) == bool(http_total), "inventario HTTP vacío incoherente")
    return by_url, {"sha256_json": digest, "resumen_auditor": summary}


def load_evidence(directory):
    """Index dated documents, never turn their content into a live HTTP success."""
    known = collections.defaultdict(list)
    files = []
    paths = {directory / name for name in BASE_EVIDENCE}
    paths.update(directory.glob("t005-diferencial-*.json"))
    for path in sorted(paths):
        data, digest = read_json(path)
        files.append({"archivo": path.name, "sha256": digest, "fecha": data["fecha"]})
        def add(url, kind, cut):
            if kind == "literal-formateado":
                return
            require(isinstance(url, str) and url and kind in EVIDENCE_TYPES, "evidencia no reconocida")
            require(re.fullmatch(r"[0-9a-f]{40}", cut) is not None, "corte de evidencia inválido")
            known[url].append({"archivo": path.name, "tipo": kind, "fecha": data["fecha"], "corte": cut})
        if "rutas" in data:
            kind = "man-pages-archive" if "tarball" in data else "git-object"
            require(len(data["rutas"]) == data["destinos"], "inventario de evidencia incompleto")
            for row in data["rutas"]:
                require(re.fullmatch(r"[0-9a-f]{64}" if kind == "man-pages-archive" else r"[0-9a-f]{40}", row[1]) is not None,
                        "hash de fuente no válido")
                add(data["url_prefijo"] + row[0] + data.get("url_sufijo", ""), kind, data["corte"])
        elif "referencias_restantes" in data:
            for row in data["referencias_restantes"]:
                require(bool(row["evidencia"]), "evidencia residual vacía")
                add(row["url_original"], row["estado"], data["corte"])
        else:
            cut = data["comparacion"]["actual"]["commit"]
            for row in data["nuevas_incertidumbres"]:
                kind = row["status"]
                if kind == "git-object":
                    require(re.fullmatch(r"[0-9a-f]{40}", row["sha1_object"]) is not None, "hash Git no válido")
                elif kind == "man-pages-archive":
                    require(re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) is not None, "hash man-pages no válido")
                elif kind == "http-200":
                    require(row["http_reintento"] == 200 and bool(row["effective"]), "reintento no documentado")
                elif kind == "fuente-corroborada-http-no-resuelto":
                    require(bool(row["nota"]), "fuente alternativa no explicada")
                add(row["url"], kind, cut)
    return dict(known), files


def summarize(urls):
    return {state: {"destinos": sum(v["estado"] == state for v in urls.values()),
                    "ocurrencias": sum(v["ocurrencias"] for v in urls.values() if v["estado"] == state)}
            for state in sorted(STATES)}


def compare(current, previous, known):
    """Include every changed/non-ok URL; retain removed, recovered and new separately."""
    transitions = collections.defaultdict(lambda: {"destinos": 0, "ocurrencias_antes": 0, "ocurrencias_ahora": 0})
    pending = {"incertidumbres_sin_evidencia": [], "roturas_observadas": []}
    entries = []
    for url in sorted(current.keys() | (previous.keys() if previous is not None else set())):
        now = current.get(url)
        before = previous.get(url) if previous is not None else None
        a = before["estado"] if before else ("ausente" if previous is not None else "sin_base")
        b = now["estado"] if now else "ausente"
        change = f"{a} -> {b}"
        t = transitions[change]
        t["destinos"] += 1
        t["ocurrencias_antes"] += before["ocurrencias"] if before else 0
        t["ocurrencias_ahora"] += now["ocurrencias"] if now else 0
        evidence = known.get(url, [])
        if b == "broken":
            pending["roturas_observadas"].append(url)
        elif b == "uncertain" and not evidence:
            pending["incertidumbres_sin_evidencia"].append(url)
        if a != b or b != "ok" or before["ocurrencias"] != now["ocurrencias"]:
            entries.append({"url": url, "transicion": change, "antes": before, "ahora": now,
                            "evidencia_documental_previa": evidence})
    known_uncertain = {u for u, d in current.items() if d["estado"] == "uncertain" and u in known}
    return {
        "resumen_actual": summarize(current),
        "resumen_anterior": summarize(previous) if previous is not None else None,
        "transiciones": dict(sorted(transitions.items())),
        "incertidumbres_con_evidencia_previa": {
            "destinos": len(known_uncertain),
            "ocurrencias": sum(current[u]["ocurrencias"] for u in known_uncertain),
        },
        "pendientes": {key: {"destinos": len(urls),
                             "ocurrencias": sum(current[u]["ocurrencias"] for u in urls),
                             "urls": urls} for key, urls in pending.items()},
        "detalle": entries,
    }


def selftest():
    def d(state, n=1):
        return {"estado": state, "ocurrencias": n, "observaciones": {"fixture": n}}
    previous = {"recurrent": d("uncertain", 2), "recovered": d("uncertain"),
                "removed": d("uncertain"), "new": d("ok"), "bad": d("ok"), "ok": d("ok")}
    current = {"recurrent": d("uncertain", 3), "recovered": d("ok"), "new": d("uncertain", 2),
               "bad": d("broken"), "newurl": d("uncertain"), "ok": d("ok")}
    known = {"recurrent": [{"tipo": "git-object"}], "bad": [{"tipo": "http-200"}]}
    report = compare(current, previous, known)
    assert report["transiciones"]["uncertain -> uncertain"] == {"destinos": 1, "ocurrencias_antes": 2, "ocurrencias_ahora": 3}
    assert report["transiciones"]["uncertain -> ok"]["destinos"] == 1
    assert report["transiciones"]["uncertain -> ausente"]["destinos"] == 1
    assert report["transiciones"]["ok -> uncertain"]["destinos"] == 1
    assert report["transiciones"]["ausente -> uncertain"]["destinos"] == 1
    assert report["pendientes"]["roturas_observadas"]["urls"] == ["bad"]
    assert report["pendientes"]["incertidumbres_sin_evidencia"]["urls"] == ["new", "newurl"]
    assert report["incertidumbres_con_evidencia_previa"] == {"destinos": 1, "ocurrencias": 3}
    assert sum(x["destinos"] for x in report["transiciones"].values()) == len(current.keys() | previous.keys())
    assert compare(current, None, known)["transiciones"]["sin_base -> uncertain"]["destinos"] == 3
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "audit.json"
        def fixture(states, external=True, count=None):
            rows = [dict(kind="http", href="https://example.invalid", status=s, detail="HTTP test") for s in states]
            counts = dict(collections.Counter("http." + s for s in states))
            path.write_text(json.dumps({"summary": {"external_requested": external, "markdown_total": 1,
                              "markdown_parsed": 1, "counts": counts, "external_unique": 1,
                              "links_total": len(rows) if count is None else count}, "results": rows}))
        fixture(["uncertain", "uncertain"])
        assert read_report(path)[0]["https://example.invalid"]["ocurrencias"] == 2
        for states, external, count in [(["skipped"], False, None), (["ok", "broken"], True, None),
                                         (["ok"], True, 2), (["skipped"], True, None)]:
            fixture(states, external, count)
            try:
                read_report(path)
            except ValueError:
                pass
            else:
                raise AssertionError("artefacto inválido aceptado")
    known, files = load_evidence(ROOT / "docs/notas")
    assert len(known) >= 2557 and len(files) >= 5
    assert "http://TREE.md" not in known
    print("Selftest seguimiento HTTP OK")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--validate-report", type=Path)
    parser.add_argument("--current", type=Path)
    parser.add_argument("--current-commit")
    parser.add_argument("--current-run")
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--previous-commit")
    parser.add_argument("--previous-run")
    parser.add_argument("--evidence-dir", type=Path, default=ROOT / "docs/notas")
    parser.add_argument("--output", type=Path, default=Path("http-monitor.json"))
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    if args.validate_report:
        read_report(args.validate_report)
        return 0
    require(args.current and args.current_commit and args.current_run, "falta procedencia del corte actual")
    require(bool(args.previous) == bool(args.previous_commit) == bool(args.previous_run), "base anterior incompleta")
    for commit in (args.current_commit, args.previous_commit):
        require(commit is None or re.fullmatch(r"[0-9a-f]{40}", commit) is not None, "SHA de commit inválido")
    current, meta = read_report(args.current)
    previous, meta_prev = read_report(args.previous) if args.previous else (None, None)
    known, evidence_files = load_evidence(args.evidence_dir)
    report = {
        "version": 1,
        "criterio": "Estados del auditor intactos; evidencia documental fechada no equivale a HTTP correcto. "
                    "Una rotura observada exige revisión aun si existe evidencia previa. No emite acta automática.",
        "corte_actual": {"commit": args.current_commit, "run": args.current_run, **meta},
        "corte_anterior": {"commit": args.previous_commit, "run": args.previous_run, **meta_prev} if meta_prev else None,
        "archivos_evidencia": evidence_files,
        **compare(current, previous, known),
    }
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {k: v for k, v in report.items() if k not in {"detalle", "archivos_evidencia"}}
    for v in summary["pendientes"].values():
        v.pop("urls")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
            out.write("## T-005: diferencial de disponibilidad HTTP\n\n")
            if previous is None:
                out.write("**Sin base anterior utilizable.** Se conserva el corte actual; no se presume estabilidad.\n\n")
            out.write("~~~json\n" + json.dumps(summary, ensure_ascii=False, indent=2) + "\n~~~\n")
    # El informe diferencial no sustituye ni modifica la salida del auditor.
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Seguimiento HTTP: {exc}", file=sys.stderr)
        sys.exit(1)
