#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Control referencial T-002: no atribuye cobertura semántica ni prueba de ejecución."""
import argparse
import collections
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

DIFF = Path('docs/kernel/superficies-expuestas/linux-7.3.10')
ROW = re.compile(r'^\|\s*(\d{3})\s*\|\s*\[[^\]]+\]\(([^)]+\.md)\)', re.M)
URL = re.compile(r'https?://[^\s)<>\]\"`]+')
SOURCE = re.compile(r'https://github\.com/gregkh/linux/(blob|tree)/([0-9a-f]{40})/([^#?]+)(?:#([^?]+))?$')
COMMIT = re.compile(r'https://github\.com/gregkh/linux/commit/([0-9a-f]{40})$')
LINES = re.compile(r'L([1-9]\d*)(?:-L([1-9]\d*))?$')
SHA = re.compile(r'[0-9a-f]{40}$')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def revision(value):
    return value['commit'] if isinstance(value, dict) else value


def manual_entries(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and value['path'].startswith('man/man'):
            yield value
        for item in value.values():
            yield from manual_entries(item)
    elif isinstance(value, list):
        for item in value:
            yield from manual_entries(item)


def git_tree(repo, ref):
    """Árbol completo del commit fijado, no de la rama móvil."""
    data = subprocess.check_output(['git', '-C', str(repo), 'ls-tree', '-r', '-t', '-z', ref])
    result = {}
    for row in data.split(b'\0'):
        if not row:
            continue
        meta, name = row.split(b'\t', 1)
        mode, kind, sha = meta.decode('ascii').split()
        result[name.decode('utf-8')] = (kind, sha, mode)
    return result


def run(root, through, kernel=None):
    diff = root / DIFF
    sem = diff / 'revision-semantica'
    inv = read_json(diff / 'inventario.json')
    refs = (inv['base']['commit'], inv['target']['commit'])
    files = collections.defaultdict(list)
    owners = {}
    errors = []
    stats = collections.Counter()
    by_lot = {}
    all_sources = set()
    first = {}
    complementary = {}
    tree_cache = {}
    line_cache = {}
    index = (sem / 'README.md').read_text(encoding='utf-8')
    inventory = {family + '/' + x['path']: x for family, group in inv['families'].items() for x in group['changes']}
    master_manual = read_json(diff / 'man-pages.json')
    primary = {x['path']: x for x in master_manual['selected_pages']}
    for n, file in ROW.findall(index):
        n = int(n)
        if file in owners:
            errors.append(f'Índice: ficha duplicada {file}')
        owners[file] = n
        files[n].append(file)
    for f in sem.glob('*.md'):
        if f.name not in owners and f.name not in {'README.md', 'recuperacion-lotes.md'} and not re.fullmatch(r'auditoria-referencial-\d{3}-\d{3}\.md', f.name):
            errors.append(f'Ficha sin clasificación en índice: {f.name}')

    def tree(ref):
        if ref not in tree_cache:
            tree_cache[ref] = git_tree(kernel, ref)
        return tree_cache[ref]

    def object_check(ref, path, kind, sha, where, maxline=None):
        if not kernel:
            return
        obj = tree(ref).get(path)
        actual = obj[1] if obj else None
        if actual != sha or (obj and obj[0] != kind):
            errors.append(f'{where}: objeto {ref}/{path}: esperado {sha}, obtenido {actual}')
            return
        if maxline is not None and actual:
            if actual not in line_cache:
                raw = subprocess.check_output(['git', '-C', str(kernel), 'cat-file', 'blob', actual])
                line_cache[actual] = raw.count(b'\n') + int(bool(raw) and not raw.endswith(b'\n'))
            if maxline > line_cache[actual]:
                errors.append(f'{where}: rango termina en {maxline}, fuente tiene {line_cache[actual]} líneas')

    for n in range(1, through + 1):
        lot = f'{n:03d}'
        mf = sem / f'lote-{lot}.json'
        m = read_json(mf)
        if int(m['lote']) != n or (revision(m['base']), revision(m['destino'])) != refs:
            errors.append(f'{lot}: identidad o extremos incorrectos')
        keys = [k for k in ('evidencia', 'fuentes_consultadas', 'fuentes') if isinstance(m.get(k), list)]
        if len(keys) != 1:
            raise ValueError(f'{lot}: esquema de fuentes ambiguo o no reconocido: {keys}')
        legacy = keys[0] == 'evidencia'
        registered = {}
        ctx = {}
        historic = {}
        historic_commits = set()
        c = collections.Counter()
        if not files[n]:
            errors.append(f'{lot}: sin fichas indexadas')
        for e in m[keys[0]]:
            path = e['ruta' if legacy else 'path']
            hashes = (e.get('blob_base' if legacy else 'base_blob'), e.get('blob_destino' if legacy else 'target_blob'))
            if path in registered:
                errors.append(f'{lot}: fuente duplicada {path}')
            registered[path] = hashes
            all_sources.add(path)
            c['registros_fuente'] += 1
            for i, (ref, sha) in enumerate(zip(refs, hashes)):
                if sha is not None and not SHA.fullmatch(sha):
                    errors.append(f'{lot}: SHA inválido {path} {sha}')
                key = ('base', 'destino')[i] if legacy else ('base_url', 'target_url')[i]
                if e.get(key):
                    c['urls_manifesto'] += 1
                    if sha is None:
                        errors.append(f'{lot}: URL de manifiesto sin objeto en {ref}/{path}')
                    if e[key] != f'https://github.com/gregkh/linux/blob/{ref}/{path}':
                        errors.append(f'{lot}: URL de manifiesto incorrecta {path}')
                object_check(ref, path, 'blob', sha, lot)
            if path in inventory:
                item = inventory[path]
                expected = tuple((item.get(side) or {}).get('sha') for side in ('old', 'new'))
                if hashes != expected:
                    errors.append(f'{lot}: discrepancia con inventario {path}')
                first.setdefault(path, n)
                c['coincidencias_inventario'] += 1
        for e in m.get('referencias_contextuales', []):
            if e['tipo'] != 'tree' or e['commit'] not in refs or not SHA.fullmatch(e['tree']):
                errors.append(f'{lot}: contexto no reconocido {e}')
            ctx[(e['commit'], e['path'])] = e['tree']
            object_check(e['commit'], e['path'], 'tree', e['tree'], lot)
        h = m.get('control_fuentes', {}).get('evidencia_historica', {})
        for e in h.get('fuentes', []):
            historic[(e['commit'], e['path'])] = e['blob']
            object_check(e['commit'], e['path'], 'blob', e['blob'], lot)
        for name, e in h.items():
            if name.startswith('commit_') and isinstance(e, dict) and 'sha' in e:
                historic_commits.add(e['sha'])
                if kernel:
                    subprocess.check_output(['git', '-C', str(kernel), 'cat-file', '-e', e['sha'] + '^{commit}'])
        ids = set()
        for contract in m.get('contratos', []):
            c['contratos_estructurados'] += 1
            cid = contract.get('id', contract.get('nombre'))
            if cid in ids:
                errors.append(f'{lot}: contrato repetido {cid}')
            ids.add(cid)
            if contract.get('ficha') and owners.get(contract['ficha']) != n:
                errors.append(f'{lot}: contrato {cid} remite a ficha ajena o ausente')
            for path in contract.get('fuentes', []):
                c['referencias_contrato'] += 1
                if path not in registered:
                    errors.append(f'{lot}: contrato {cid} sin fuente {path}')

        manual = m.get('cruce_man_pages', m.get('man_pages', m.get('manual')))
        manual_by_path = {}
        for e in manual_entries(manual):
            path = e['path']
            hashes = (e.get('old_sha256', e.get('base_sha256')), e.get('new_sha256', e.get('target_sha256')))
            manual_by_path[path] = hashes
            c['referencias_manual'] += 1
            if path in primary:
                ref = primary[path]
                c['referencias_manual_central'] += 1
                if any(hashes) and hashes != (ref['old_sha256'], ref['new_sha256']):
                    errors.append(f'{lot}: hashes man-pages no coinciden {path}')
                for k in ('status', 'screening', 'translation'):
                    if e.get(k) is not None and ref.get(k) is not None and e[k] != ref[k]:
                        errors.append(f'{lot}: man-pages {path}: {k} discrepante')
            else:
                c['referencias_manual_complementaria'] += 1
                if not all(hashes) or (path in complementary and complementary[path] != hashes):
                    errors.append(f'{lot}: referencia complementaria sin par de hashes consistente {path}')
                complementary[path] = hashes
        cited_sources = set()
        for file in files[n]:
            c['fichas'] += 1
            content = (sem / file).read_text(encoding='utf-8')
            if not re.search(r'\]\(lote-' + lot + r'\.json\)', content):
                errors.append(f'{lot}: {file} sin enlace directo al manifiesto')
            for i, line in enumerate(content.splitlines(), 1):
                where = f'{lot}/{file}:{i}'
                if line.startswith('|'):
                    manual_path = re.search(r'\bman/man[\w]+/[^|\s`]+', line)
                    manual_hashes = re.findall(r'\b[0-9a-f]{64}\b', line)
                    if manual_path and len(manual_hashes) >= 2:
                        c['filas_tabla_manual_hash'] += 1
                        if manual_by_path.get(manual_path[0]) != tuple(manual_hashes[:2]):
                            errors.append(f'{where}: fila de man-pages sin par de hashes coincidente en manifiesto: {manual_path[0]}')
                for url in URL.findall(line):
                    c['enlaces_kernel'] += 1
                    match = SOURCE.fullmatch(url)
                    if not match:
                        commit = COMMIT.fullmatch(url)
                        if not commit or commit[1] not in historic_commits:
                            errors.append(f'{where}: URL no clasificada {url}')
                        continue
                    kind, ref, path, anchor = match.groups()
                    if kind == 'tree':
                        sha = ctx.get((ref, path))
                    elif ref in refs:
                        sha = registered.get(path, (None, None))[refs.index(ref)]
                        if sha:
                            cited_sources.add(path)
                    else:
                        sha = historic.get((ref, path))
                    if not sha:
                        errors.append(f'{where}: referencia sin evidencia para extremo/tipo {url}')
                        continue
                    maxline = None
                    if anchor:
                        mline = LINES.fullmatch(anchor)
                        if kind != 'blob' or not mline or int(mline[2] or mline[1]) < int(mline[1]):
                            errors.append(f'{where}: ancla inválida {anchor}')
                        else:
                            maxline = int(mline[2] or mline[1])
                            c['anclas_fuente'] += 1
                    object_check(ref, path, kind, sha, where, maxline)
                for label, url in re.findall(r'\[([^\]]+)\]\((https://github\.com/gregkh/linux/(?:blob|tree)/[^)]+)\)', line):
                    link = SOURCE.fullmatch(url)
                    if not link:
                        continue
                    _, ref, _, anchor = link.groups()
                    versions = [v for v in ('6.18.66', '7.3.10') if v in label]
                    if len(versions) == 1 and ref in refs:
                        c['etiquetas_version_explicita'] += 1
                        if ref != refs[('6.18.66', '7.3.10').index(versions[0])]:
                            errors.append(f'{where}: versión visible no coincide con extremo {url}')
                    interval = re.search(r'(?:\bL(\d+)(?:-L(\d+))?|:(\d+)[–-](\d+))$', label)
                    if anchor and interval and LINES.fullmatch(anchor):
                        start, end = (interval[1], interval[2] or interval[1]) if interval[1] else (interval[3], interval[4])
                        bounds = LINES.fullmatch(anchor)
                        c['etiquetas_rango_explicito'] += 1
                        if (start, end) != (bounds[1], bounds[2] or bounds[1]):
                            errors.append(f'{where}: rango visible distinto de ancla {url}')
                for href in re.findall(r'\]\(([^)]+)\)', line):
                    if not re.match(r'^(https?:|mailto:)', href):
                        path = unquote(href.split('#', 1)[0])
                        if path and not (sem / Path(file).parent / path).exists():
                            errors.append(f'{where}: destino relativo ausente {href}')
            c['registros_sin_enlace_directo_en_ficha'] = len(set(registered) - cited_sources)
        by_lot[lot] = dict(c)
        stats.update(c)
    if kernel:
        for family, group in inv['families'].items():
            a, b = [{p[len(family)+1:]: ent for p, ent in tree(ref).items() if ent[0] == 'blob' and p.startswith(family + '/')} for ref in refs]
            changed = {p for p in (a.keys() | b.keys()) if a.get(p) != b.get(p)}
            expected = {e['path'] for e in group['changes']}
            if changed != expected:
                errors.append(f'{family}: delta de rutas distinto del inventario')
            for e in group['changes']:
                path = e['path']
                actual = [dict(sha=x[1], mode=x[2]) if x else None for x in (a.get(path), b.get(path))]
                expected_pair = [e.get('old'), e.get('new')]
                status = 'added' if not actual[0] else 'removed' if not actual[1] else 'modified'
                if actual != expected_pair or status != e['status']:
                    errors.append(f'{family}/{path}: objetos/modos/estado del inventario discrepantes')
    return {'hasta': through, 'extremos': refs, 'control_git_local': bool(kernel),
            'totales': dict(stats), 'rutas_de_fuente_distintas': len(all_sources),
            'rutas_inventario': len(inventory), 'rutas_literalmente_referenciadas': len(first),
            'residual_literal': len(inventory)-len(first), 'primeras_referencias': first,
            'complementarias_distintas': len(complementary), 'por_lote': by_lot,
            'errores': errors, 'limite': 'No verifica equivalencia semántica, traducción, tarballs, firmas ni ejecución. Sin --kernel no valida objetos upstream ni límites máximos de anclas.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--through', type=int, required=True)
    p.add_argument('--kernel', type=Path, help='Repositorio Git local de Linux que contiene ambos extremos y antecedentes')
    p.add_argument('--output', type=Path)
    args = p.parse_args()
    if args.through < 1:
        p.error('--through debe ser positivo')
    try:
        result = run(args.root.resolve(), args.through, args.kernel)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f'Auditoría no ejecutada íntegramente: {exc}', file=sys.stderr)
        return 2
    output = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        args.output.write_text(output, encoding='utf-8')
    print(output, end='')
    return int(bool(result['errores']))


if __name__ == '__main__':
    sys.exit(main())
