"""Import, reconcile, and switch sealed corpus releases in PostgreSQL + pgvector."""
import argparse
import contextlib
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import sqlite3
import struct
import subprocess
import sys
import tempfile
import types


def _self():
    return sys.modules.get(__name__) or types.SimpleNamespace(**globals())

TOOLS_DIR = Path(__file__).resolve().parent
PSQL_OPTS = ('-v', 'ON_ERROR_STOP=1', '-AtqX', '-F', '\t')
UNSAFE_COPY = ('\t', '\n', '\r', '\\')
DTYPE_SPEC = {
    'float16': ('e', 2, 'halfvec', 'halfvec_ip_ops'),
    'float32': ('f', 4, 'vector', 'vector_ip_ops'),
}
_MODS = {}


class Refusal(Exception):
    pass


def refuse(code, detail):
    raise Refusal(f'{code}: {detail}')


def load_tool(name):
    if name not in _MODS:
        spec = importlib.util.spec_from_file_location(f'corpus_tool_{name}', TOOLS_DIR / f'{name}.py')
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _MODS[name] = mod
    return _MODS[name]


def sql_str(value):
    if '\x00' in value:
        refuse('release_invalid', 'null byte in SQL string')
    return "'" + value.replace("'", "''") + "'"


def check_copy_text(value, label):
    if not isinstance(value, str) or any(ch in value for ch in UNSAFE_COPY):
        refuse('release_invalid', f'unsafe COPY character in {label}')


def load_release(directory):
    rel = load_tool('release')
    directory = Path(directory)
    try:
        raw = (directory / 'manifest.json').read_bytes()
        manifest = json.loads(raw)
    except (OSError, ValueError, TypeError) as e:
        refuse('release_invalid', f'manifest unreadable: {e}')
    if not (rel.form(manifest) and raw == rel.encoded(manifest)):
        refuse('release_invalid', 'manifest form invalid')
    if rel.release_id(manifest) != manifest['release_id'] or directory.name != manifest['release_id']:
        refuse('release_invalid', 'release_id mismatch')
    if not (rel.relative(manifest['index']['file']) and all(rel.relative(x['path']) for x in manifest['withdrawn'])):
        refuse('release_invalid', 'non-relative path in manifest')
    index_path = directory / manifest['index']['file']
    try:
        if (index_path.is_symlink() or index_path.stat().st_size != manifest['index']['bytes']
                or rel.digest(index_path) != manifest['index']['sha256']):
            refuse('release_invalid', 'index bytes or digest mismatch')
    except OSError as e:
        refuse('release_invalid', f'index unreadable: {e}')
    recipe = manifest['recipe']
    dtype, dim = recipe.get('dtype'), recipe.get('dim')
    if dtype not in DTYPE_SPEC or not isinstance(dim, int) or isinstance(dim, bool) or dim <= 0:
        refuse('release_invalid', f'unsupported recipe dtype={dtype!r} dim={dim!r}')
    try:
        with contextlib.closing(rel.database(index_path, immutable=True)) as db:
            meta = dict(db.execute('SELECT key, value FROM meta'))
            if int(meta.get('dim', -1)) != dim or meta.get('dtype') != dtype:
                refuse('release_invalid', 'index meta disagrees with manifest recipe')
    except (OSError, sqlite3.Error, ValueError, TypeError) as e:
        refuse('release_invalid', f'index unreadable: {e}')
    return directory, manifest, index_path


def unpack_vec(blob, fmt, dim, expected_bytes):
    if not isinstance(blob, (bytes, bytearray, memoryview)) or len(blob) != expected_bytes:
        refuse('release_invalid', 'embedding blob length mismatch')
    vals = struct.unpack(f'{dim}{fmt}', blob)
    if not all(math.isfinite(x) for x in vals):
        refuse('release_invalid', 'non-finite value in embedding')
    return vals


def format_vec(vals):
    return '[' + ','.join(map(repr, vals)) + ']'


def hash_identity(rows):
    ordered = sorted(rows, key=lambda r: (r[0].encode('utf-8'), int(r[1]), int(r[2])))
    h = hashlib.sha256()
    for path, start_line, end_line, sha in ordered:
        h.update(f'{path}\t{int(start_line)}\t{int(end_line)}\t{sha}\n'.encode('utf-8'))
    return h.hexdigest()


def sqlite_identity(index_path):
    rel = load_tool('release')
    try:
        with contextlib.closing(rel.database(index_path, immutable=True)) as db:
            rows = db.execute('SELECT path, start_line, end_line, sha256 FROM chunks').fetchall()
    except sqlite3.Error as e:
        refuse('release_invalid', f'cannot read chunks: {e}')
    return hash_identity(rows)


def transport_cmd(args):
    db = args.db or 'corpus'
    psql = os.environ.get('CORPUS_PSQL', '').strip()
    if psql:
        return [psql, '-U', 'postgres', '-d', db, *PSQL_OPTS]
    if getattr(args, 'container', None):
        return ['docker', 'exec', '-u', 'postgres', '-i', args.container, 'psql', '-U', 'postgres', '-d', db, *PSQL_OPTS]
    refuse('no_transport', 'set CORPUS_PSQL or pass --container')


def _v2():
    return load_tool('release_pg_v2')


def run_psql(cmd, sql_writer):
    with (tempfile.TemporaryFile(mode='w+t', encoding='utf-8') as out_f,
          tempfile.TemporaryFile(mode='w+t', encoding='utf-8') as err_f):
        try:
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=out_f, stderr=err_f,
                                    text=True, encoding='utf-8')
        except OSError as e:
            refuse('no_transport', str(e))
        try:
            proc.stdin.write(sql_writer) if isinstance(sql_writer, str) else sql_writer(proc.stdin)
            proc.stdin.close()
        except BrokenPipeError:
            with contextlib.suppress(OSError):
                proc.stdin.close()
        rc = proc.wait()
        out_f.seek(0)
        err_f.seek(0)
        out, err = out_f.read(), err_f.read()
    if rc != 0:
        refuse('psql_failed', ' '.join(err.strip().splitlines()) or f'exit status {rc}')
    return out


def parse_rows(text):
    return [line.rstrip('\r\n').split('\t') for line in text.splitlines()]


def pg_probe_release(cmd, rid):
    sql = (
        "SELECT COALESCE((SELECT format_type(atttypid, atttypmod) FROM pg_attribute "
        "WHERE attrelid = to_regclass('corpus_chunks') AND attname = 'embedding' AND attnum > 0 AND NOT attisdropped), ''), "
        "CASE WHEN to_regclass('corpus_releases') IS NULL THEN '0' ELSE "
        "(xpath('/row/c/text()', query_to_xml(format('SELECT count(*) AS c FROM corpus_releases WHERE release_id = %L', "
        f"{sql_str(rid)}), false, true, '')))[1]::text END;\n"
    )
    rows = parse_rows(run_psql(cmd, sql))
    if not rows or len(rows[0]) < 2:
        refuse('psql_failed', 'unexpected probe response')
    return rows[0][0].rsplit('.', 1)[-1], int(rows[0][1]) > 0


def validate_release_for_copy(manifest, index_path):
    rel = load_tool('release')
    dim, dtype = manifest['recipe']['dim'], manifest['recipe']['dtype']
    fmt, width, _, _ = DTYPE_SPEC[dtype]
    expected_bytes = dim * width
    check_copy_text(manifest['release_id'], 'release_id')
    for entry in manifest['withdrawn']:
        check_copy_text(entry['path'], 'withdrawn.path')
    try:
        with contextlib.closing(rel.database(index_path, immutable=True)) as db:
            for path, root, sha in db.execute('SELECT path, root, sha256 FROM files'):
                check_copy_text(path, 'files.path')
                check_copy_text(root, 'files.root')
                check_copy_text(sha, 'files.sha256')
            zero_vectors = 0
            cur = db.execute('SELECT path, sha256, source_class, embedding FROM chunks')
            while batch := cur.fetchmany(512):
                for path, sha, cls, blob in batch:
                    check_copy_text(path, 'chunks.path')
                    check_copy_text(sha, 'chunks.sha256')
                    check_copy_text(cls, 'chunks.source_class')
                    if isinstance(blob, (bytes, bytearray, memoryview)) and len(blob) == 0:
                        zero_vectors += 1
                        continue
                    vals = unpack_vec(blob, fmt, dim, expected_bytes)
                    if not any(vals):
                        zero_vectors += 1
            if zero_vectors:
                refuse('zero_vectors', f'{zero_vectors} empty or all-zero vector{"s" if zero_vectors != 1 else ""}')
    except sqlite3.Error as e:
        refuse('release_invalid', f'cannot scan index: {e}')


def write_import_sql(out, manifest, index_path):
    rel = load_tool('release')
    rid = manifest['release_id']
    dim, dtype = manifest['recipe']['dim'], manifest['recipe']['dtype']
    fmt, width, pg_type, opclass = DTYPE_SPEC[dtype]
    expected_bytes = dim * width
    manifest_json = json.dumps(manifest, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    out.write(
        "BEGIN;\n"
        "SET LOCAL standard_conforming_strings = on;\n"
        "CREATE EXTENSION IF NOT EXISTS vector;\n"
        "DO $$ BEGIN IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'corpus_reader') THEN"
        " CREATE ROLE corpus_reader NOLOGIN; END IF; END $$;\n"
        "CREATE TABLE IF NOT EXISTS corpus_releases (release_id text PRIMARY KEY, corpus_commit text NOT NULL, manifest jsonb NOT NULL);\n"
        "CREATE TABLE IF NOT EXISTS corpus_files (release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,"
        " path text NOT NULL, root text NOT NULL, sha256 text NOT NULL, PRIMARY KEY (release_id, path));\n"
        "CREATE TABLE IF NOT EXISTS corpus_chunks (release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,"
        " path text NOT NULL, start_line integer NOT NULL, end_line integer NOT NULL, sha256 text NOT NULL,"
        f" source_class text NOT NULL, embedding {pg_type}({dim}) NOT NULL);\n"
        "CREATE TABLE IF NOT EXISTS corpus_withdrawn (release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,"
        " path text NOT NULL, PRIMARY KEY (release_id, path));\n"
        "CREATE TABLE IF NOT EXISTS corpus_current (release_id text NOT NULL REFERENCES corpus_releases(release_id),"
        " previous text REFERENCES corpus_releases(release_id));\n"
        "CREATE UNIQUE INDEX IF NOT EXISTS corpus_current_one_row ON corpus_current ((true));\n"
        f"CREATE INDEX IF NOT EXISTS corpus_chunks_embedding_hnsw ON corpus_chunks USING hnsw (embedding {opclass});\n"
        "GRANT SELECT ON corpus_releases, corpus_files, corpus_chunks, corpus_withdrawn, corpus_current TO corpus_reader;\n"
        "ALTER TABLE corpus_files ENABLE ROW LEVEL SECURITY;\n"
        "ALTER TABLE corpus_chunks ENABLE ROW LEVEL SECURITY;\n"
        "DO $$ BEGIN\n"
        "  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE schemaname = current_schema() AND tablename = 'corpus_files'"
        " AND policyname = 'corpus_files_reader_not_withdrawn') THEN\n"
        "    CREATE POLICY corpus_files_reader_not_withdrawn ON corpus_files FOR SELECT TO corpus_reader USING"
        " (NOT EXISTS (SELECT 1 FROM corpus_withdrawn w WHERE w.release_id = corpus_files.release_id AND w.path = corpus_files.path));\n"
        "  END IF;\n"
        "  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE schemaname = current_schema() AND tablename = 'corpus_chunks'"
        " AND policyname = 'corpus_chunks_reader_not_withdrawn') THEN\n"
        "    CREATE POLICY corpus_chunks_reader_not_withdrawn ON corpus_chunks FOR SELECT TO corpus_reader USING"
        " (NOT EXISTS (SELECT 1 FROM corpus_withdrawn w WHERE w.release_id = corpus_chunks.release_id AND w.path = corpus_chunks.path));\n"
        "  END IF;\n"
        "END $$;\n"
        "INSERT INTO corpus_releases (release_id, corpus_commit, manifest) VALUES ("
        f"{sql_str(rid)}, {sql_str(manifest['corpus_commit'])}, {sql_str(manifest_json)}::jsonb);\n"
    )
    with contextlib.closing(rel.database(index_path, immutable=True)) as db:
        out.write("COPY corpus_files (release_id, path, root, sha256) FROM STDIN;\n")
        cur = db.execute('SELECT path, root, sha256 FROM files ORDER BY path')
        while batch := cur.fetchmany(512):
            for path, root, sha in batch:
                out.write(f'{rid}\t{path}\t{root}\t{sha}\n')
        out.write("\\.\nCOPY corpus_chunks (release_id, path, start_line, end_line, sha256, source_class, embedding) FROM STDIN;\n")
        cur = db.execute('SELECT path, start_line, end_line, sha256, source_class, embedding FROM chunks')
        while batch := cur.fetchmany(512):
            for path, start_line, end_line, sha, cls, blob in batch:
                out.write(f'{rid}\t{path}\t{start_line}\t{end_line}\t{sha}\t{cls}\t{format_vec(unpack_vec(blob, fmt, dim, expected_bytes))}\n')
        out.write("\\.\n")
    out.write("COPY corpus_withdrawn (release_id, path) FROM STDIN;\n")
    for entry in manifest['withdrawn']:
        out.write(f"{rid}\t{entry['path']}\n")
    out.write("\\.\nCOMMIT;\n")


def cmd_import(args):
    rel_dir, manifest, index_path = load_release(args.release)
    validate_release_for_copy(manifest, index_path)
    if getattr(args, 'schema_version', 'auto') == '2':
        return _v2().cmd_import_v2(_self(), args, rel_dir, manifest, index_path)
    if args.dry_run:
        write_import_sql(sys.stdout, manifest, index_path)
        return 0
    cmd = transport_cmd(args)
    expected_type = f"{DTYPE_SPEC[manifest['recipe']['dtype']][2]}({manifest['recipe']['dim']})"
    emb_type, exists = pg_probe_release(cmd, manifest['release_id'])
    if emb_type and emb_type != expected_type:
        refuse('release_invalid', f'database embedding type {emb_type} differs from {expected_type}')
    if exists:
        print('exists')
        return 0
    run_psql(cmd, lambda fh: write_import_sql(fh, manifest, index_path))
    return 0


def cmd_identity(args):
    if not args.pg:
        _, _, index_path = load_release(args.target)
        print(sqlite_identity(index_path))
        return 0
    cmd = transport_cmd(args)
    req_sv = getattr(args, 'schema_version', 'auto')
    if req_sv == '2':
        if not _v2().pg_probe_release_v2(_self(), cmd, args.target)['v2_present']:
            refuse('release_missing', f'{args.target} (schema_version=2)')
        tbl = 'corpus_chunks_v2'
    else:
        if not pg_probe_release(cmd, args.target)[1]:
            refuse('release_missing', args.target)
        tbl = 'corpus_chunks'
    sql = (f"SELECT path, start_line, end_line, sha256 FROM {tbl}"
           f" WHERE release_id = {sql_str(args.target)} ORDER BY path COLLATE \"C\", start_line, end_line;\n")
    print(hash_identity(parse_rows(run_psql(cmd, sql))))
    return 0


def select_queries(index_path, manifest, queries_per_class):
    rel = load_tool('release')
    dim, dtype = manifest['recipe']['dim'], manifest['recipe']['dtype']
    fmt, width, _, _ = DTYPE_SPEC[dtype]
    expected_bytes = dim * width
    by_class = {}
    with contextlib.closing(rel.database(index_path, immutable=True)) as db:
        file_count = db.execute('SELECT COUNT(*) FROM files').fetchone()[0]
        rows = db.execute('SELECT id, path, start_line, end_line, sha256, source_class FROM chunks').fetchall()
        for row in rows:
            by_class.setdefault(row[5], []).append(row)
        selected = []
        for cls in sorted(by_class):
            group = sorted(by_class[cls], key=lambda r: (r[1].encode('utf-8'), int(r[2]), int(r[3])))
            n = len(group)
            idxs = range(n) if n < queries_per_class else ((k * (n - 1)) // (queries_per_class - 1) for k in range(queries_per_class))
            for i in idxs:
                r = group[i]
                blob = db.execute('SELECT embedding FROM chunks WHERE id = ?', (r[0],)).fetchone()[0]
                selected.append((cls, r[1], int(r[2]), int(r[3]), unpack_vec(blob, fmt, dim, expected_bytes)))
    return file_count, len(rows), hash_identity([(r[1], r[2], r[3], r[4]) for r in rows]), selected


def cmd_reconcile(args):
    if args.queries < 2:
        refuse('release_invalid', '--queries must be at least 2')
    _, manifest, index_path = load_release(args.release)
    cmd = transport_cmd(args)
    rid = manifest['release_id']
    if getattr(args, 'schema_version', 'auto') == '2':
        probe = _v2().pg_probe_release_v2(_self(), cmd, rid)
        return _v2().cmd_reconcile_v2(_self(), args, manifest, index_path, cmd, rid, probe)
    if not pg_probe_release(cmd, rid)[1]:
        refuse('release_missing', rid)
    sq_files, sq_chunks, sq_id, selected = select_queries(index_path, manifest, args.queries)
    withdrawn_paths = [x['path'] for x in manifest['withdrawn']]
    w_ex_f = "EXISTS (SELECT 1 FROM corpus_withdrawn w WHERE w.release_id = f.release_id AND w.path = f.path)"
    w_ex_c = "EXISTS (SELECT 1 FROM corpus_withdrawn w WHERE w.release_id = c.release_id AND w.path = c.path)"
    if withdrawn_paths:
        w_list = ', '.join(sql_str(p) for p in withdrawn_paths)
        w_ex_f, w_ex_c = f"(f.path IN ({w_list}) OR {w_ex_f})", f"(c.path IN ({w_list}) OR {w_ex_c})"
    rid_sql = sql_str(rid)
    meta_sql = (
        f"BEGIN;\nSELECT 'counts', (SELECT count(*) FROM corpus_files WHERE release_id = {rid_sql}),"
        f" (SELECT count(*) FROM corpus_chunks WHERE release_id = {rid_sql}),"
        f" (SELECT count(*) FROM corpus_withdrawn WHERE release_id = {rid_sql});\n"
        f"SELECT 'id', path, start_line, end_line, sha256 FROM corpus_chunks WHERE release_id = {rid_sql}"
        " ORDER BY path COLLATE \"C\", start_line, end_line;\n"
        "SET LOCAL ROLE corpus_reader;\n"
        f"SELECT 'reader_files', count(*) FROM corpus_files f WHERE f.release_id = {rid_sql} AND {w_ex_f};\n"
        f"SELECT 'reader_chunks', count(*) FROM corpus_chunks c WHERE c.release_id = {rid_sql} AND {w_ex_c};\nCOMMIT;\n"
    )
    pg_counts = {'files': -1, 'chunks': -1, 'withdrawn': -1}
    pg_id_rows, reader_files, reader_chunks = [], -1, -1
    for cols in parse_rows(run_psql(cmd, meta_sql)):
        if cols[0] == 'counts':
            pg_counts = {'files': int(cols[1]), 'chunks': int(cols[2]), 'withdrawn': int(cols[3])}
        elif cols[0] == 'id':
            pg_id_rows.append((cols[1], int(cols[2]), int(cols[3]), cols[4]))
        elif cols[0] == 'reader_files':
            reader_files = int(cols[1])
        elif cols[0] == 'reader_chunks':
            reader_chunks = int(cols[1])
    pg_id = hash_identity(pg_id_rows)

    col_type = f"{DTYPE_SPEC[manifest['recipe']['dtype']][2]}({manifest['recipe']['dim']})"
    def write_query_sql(fh):
        fh.write("BEGIN;\nSET LOCAL enable_indexscan = off;\nSET LOCAL enable_bitmapscan = off;\nSET LOCAL enable_indexonlyscan = off;\n")
        for qid, (cls, _, _, _, vals) in enumerate(selected):
            vec_expr = f"{sql_str(format_vec(vals))}::{col_type}"
            fh.write(
                f"SELECT 'top10', {qid}, path, start_line, end_line, -(embedding <#> {vec_expr}) FROM corpus_chunks"
                f" WHERE release_id = {rid_sql} ORDER BY embedding <#> {vec_expr}, path COLLATE \"C\", start_line LIMIT 10;\n"
                f"SELECT 'cls_exact', {qid}, path, start_line, end_line FROM corpus_chunks WHERE release_id = {rid_sql}"
                f" AND source_class = {sql_str(cls)} ORDER BY embedding <#> {vec_expr}, path COLLATE \"C\", start_line LIMIT 10;\n"
            )
        fh.write("COMMIT;\nBEGIN;\nSET LOCAL enable_seqscan = off;\n")
        for qid, (cls, _, _, _, vals) in enumerate(selected):
            vec_expr = f"{sql_str(format_vec(vals))}::{col_type}"
            fh.write(
                f"SELECT 'cls_hnsw', {qid}, path, start_line, end_line FROM corpus_chunks WHERE release_id = {rid_sql}"
                f" AND source_class = {sql_str(cls)} ORDER BY embedding <#> {vec_expr} LIMIT 10;\n"
            )
        fh.write("COMMIT;\n")

    pg_top10 = {i: [] for i in range(len(selected))}
    cls_exact = {i: [] for i in range(len(selected))}
    cls_hnsw = {i: [] for i in range(len(selected))}
    if selected:
        for cols in parse_rows(run_psql(cmd, write_query_sql)):
            tag, qid, key = cols[0], int(cols[1]), (cols[2], int(cols[3]), int(cols[4]))
            if tag == 'top10':
                pg_top10[qid].append((key, float(cols[5])))
            elif tag == 'cls_exact':
                cls_exact[qid].append(key)
            elif tag == 'cls_hnsw':
                cls_hnsw[qid].append(key)

    backend = load_tool('find').SqliteNumpyBackend(vector_db=index_path, immutable=True)
    identical, failed, recall_acc = 0, 0, {}
    for qid, (cls, _, _, _, vals) in enumerate(selected):
        sq_hits = backend.search(vals, 'all')[:20]
        sq_keys20 = {(r['path'], int(r['start_line']), int(r['end_line'])): float(sc) for sc, r in sq_hits}
        sq_top10 = [(r['path'], int(r['start_line']), int(r['end_line'])) for _, r in sq_hits[:10]]
        pg_keys = [k for k, _ in pg_top10[qid]]
        if pg_keys == sq_top10:
            identical += 1
        expected_n = len(sq_top10)
        tenth_score = float(sq_hits[expected_n - 1][0]) if expected_n else 0.0
        if not (len(pg_keys) == expected_n and len(set(pg_keys)) == len(set(sq_top10))
                and all(k in sq_keys20 and sq_keys20[k] >= tenth_score - 1e-4 for k in pg_keys)):
            failed += 1
        ex_set = set(cls_exact[qid])
        recall_acc.setdefault(cls, []).append((len(ex_set & set(cls_hnsw[qid])) / len(ex_set)) if ex_set else 1.0)

    m_counts = {'files': manifest['counts']['files'], 'chunks': manifest['counts']['chunks'], 'withdrawn': len(withdrawn_paths)}
    identity_ok = sq_id == pg_id
    counts_ok = (pg_counts['files'] == sq_files == m_counts['files']
                 and pg_counts['chunks'] == sq_chunks == m_counts['chunks']
                 and pg_counts['withdrawn'] == m_counts['withdrawn'])
    top10_ok, reader_ok = failed == 0, (reader_files == 0 and reader_chunks == 0)
    overall_ok = identity_ok and counts_ok and top10_ok and reader_ok
    report = {
        'release_id': rid, 'ok': overall_ok,
        'identity': {'ok': identity_ok, 'sqlite': sq_id, 'pg': pg_id},
        'counts': {'ok': counts_ok, 'manifest': m_counts, 'sqlite': {'files': sq_files, 'chunks': sq_chunks}, 'pg': pg_counts},
        'top10': {'ok': top10_ok, 'queries': len(selected), 'identical': identical, 'failed': failed},
        'recall_by_class': {cls: {'queries': len(v), 'recall': round(sum(v) / len(v), 4)} for cls, v in sorted(recall_acc.items())},
        'reader': {'ok': reader_ok, 'withdrawn_files_visible': reader_files, 'withdrawn_chunks_visible': reader_chunks},
    }
    print(json.dumps(report, sort_keys=True))
    return 0 if overall_ok else 1


def pg_read_current(cmd):
    rows = parse_rows(run_psql(cmd, "SELECT CASE WHEN to_regclass('corpus_current') IS NULL THEN '' ELSE '1' END;\n"))
    if not rows or rows[0][0] != '1':
        return None
    cur_rows = parse_rows(run_psql(cmd, "SELECT release_id, COALESCE(previous, '') FROM corpus_current;\n"))
    return (cur_rows[0][0], cur_rows[0][1] or None) if cur_rows else None


def pg_write_current(cmd, release_id, previous):
    prev_sql = 'NULL' if previous is None else sql_str(previous)
    run_psql(cmd, f"BEGIN;\nDELETE FROM corpus_current;\nINSERT INTO corpus_current (release_id, previous) VALUES ({sql_str(release_id)}, {prev_sql});\nCOMMIT;\n")


def cmd_switch(args):
    cmd = transport_cmd(args)
    req_sv = getattr(args, 'schema_version', 'auto')
    if req_sv == '2' or getattr(args, 'releases_dir', None):
        v2 = _v2()
        resolved_sv = v2.resolve_schema_version(_self(), cmd, args.release_id, req_sv)
        return v2.transition(_self(), cmd, 'switch', args.release_id, resolved_sv,
                             releases_dir=getattr(args, 'releases_dir', None),
                             require_validated=(resolved_sv == 2))
    # S6: Refuse bare v1 switch if corpus_current is already on schema_version=2 or has an in-flight transition.
    has_sv = run_psql(cmd, "SELECT count(*) FROM information_schema.columns WHERE table_name='corpus_current' AND column_name='active_schema_version';\n").strip() == '1'
    if has_sv:
        cur_sv = run_psql(cmd, "SELECT COALESCE((SELECT active_schema_version::text FROM corpus_current LIMIT 1), '1');\n").strip()
        if cur_sv == '2':
            refuse('schema_v2_active', 'pass --releases-dir and --schema-version when switching from v2')
    if not pg_probe_release(cmd, args.release_id)[1]:
        refuse('release_missing', args.release_id)
    cur = pg_read_current(cmd)
    if cur is not None and cur[0] == args.release_id:
        return 0
    pg_write_current(cmd, args.release_id, cur[0] if cur is not None else None)
    return 0


def cmd_rollback(args):
    cmd = transport_cmd(args)
    if getattr(args, 'releases_dir', None):
        v2 = _v2()
        cur = v2.pg_read_current_v2(_self(), cmd)
        if cur is None or not cur['previous']:
            refuse('no_previous', 'no previous release')
        return v2.transition(_self(), cmd, 'rollback', cur['previous'],
                             cur['previous_schema_version'] or 1, releases_dir=args.releases_dir)
    has_sv = run_psql(cmd, "SELECT count(*) FROM information_schema.columns WHERE table_name='corpus_current' AND column_name='active_schema_version';\n").strip() == '1'
    if has_sv:
        cur_sv = run_psql(cmd, "SELECT COALESCE((SELECT active_schema_version::text FROM corpus_current LIMIT 1), '1');\n").strip()
        if cur_sv == '2':
            refuse('schema_v2_active', 'pass --releases-dir when rolling back from v2')
    cur = pg_read_current(cmd)
    if cur is None or not cur[1]:
        refuse('no_previous', 'no previous release')
    if not pg_probe_release(cmd, cur[1])[1]:
        refuse('release_missing', cur[1])
    pg_write_current(cmd, cur[1], cur[0])
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description='Import, reconcile, and switch corpus releases in PostgreSQL + pgvector.')
    p.add_argument('--container', default=None)
    p.add_argument('--db', default=None)
    sub = p.add_subparsers(dest='command', required=True)
    def add_common(sp):
        sp.add_argument('--container', default=argparse.SUPPRESS)
        sp.add_argument('--db', default=argparse.SUPPRESS)
        return sp
    add_common(sub.add_parser('migrate-v2'))
    sp_imp = add_common(sub.add_parser('import'))
    sp_imp.add_argument('release')
    sp_imp.add_argument('--dry-run', action='store_true')
    sp_imp.add_argument('--schema-version', choices=('auto', '1', '2'), default='auto')
    sp_imp.add_argument('--corpus-root', default=None)
    sp_imp.add_argument('--skip-disk-check', action='store_true')
    sp_id = add_common(sub.add_parser('identity'))
    sp_id.add_argument('--pg', action='store_true')
    sp_id.add_argument('--schema-version', choices=('auto', '1', '2'), default='auto')
    sp_id.add_argument('target')
    sp_rec = add_common(sub.add_parser('reconcile'))
    sp_rec.add_argument('release')
    sp_rec.add_argument('--queries', type=int, default=3)
    sp_rec.add_argument('--schema-version', choices=('auto', '1', '2'), default='auto')
    sp_sw = add_common(sub.add_parser('switch'))
    sp_sw.add_argument('release_id')
    sp_sw.add_argument('--schema-version', choices=('auto', '1', '2'), default='auto')
    sp_sw.add_argument('--releases-dir', default=None)
    add_common(sub.add_parser('rollback')).add_argument('--releases-dir', default=None)
    sp_rv = add_common(sub.add_parser('recover'))
    sp_rv.add_argument('--releases-dir', default=None)
    sp_rv.add_argument('--abort-inflight', action='store_true')
    args = p.parse_args(argv)
    me = _self()
    try:
        return {'migrate-v2': lambda a: _v2().cmd_migrate_v2(me, a),
                'import': cmd_import, 'identity': cmd_identity, 'reconcile': cmd_reconcile,
                'switch': cmd_switch, 'rollback': cmd_rollback,
                'recover': lambda a: _v2().cmd_recover(me, a)}[args.command](args)
    except Refusal as e:
        print(f'release_pg: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
