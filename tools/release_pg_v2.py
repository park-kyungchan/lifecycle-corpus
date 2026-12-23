"""Shadow v2 PostgreSQL 17 + pgvector helpers for tools/release_pg.py (stdlib only).

Implements Round 4 contract locks:
- MF-01: Independent v1/v2 catalog probe, additive migration on HEAD schema (no `id` column on
         `corpus_current`), full-file `sha256` preserved separately from verbatim `chunk_sha256`.
- MF-02: Locked 5-step transition journal keyed on (release_id, schema_version) + roll-forward
         crash recovery (`from_rid == to_rid` safe), exact 4-field current.json via `.current.lock`.
- MF-03 / SF-02: REVOKE direct child partition SELECT from corpus_reader, FORCE ROW LEVEL SECURITY
         with explicit writer policy, uniform eligibility across parent/child/legacy, superseded 0.55x.
- MF-05 / SF-03 / SF-06: Single DISTANCE_SPEC (`halfvec_ip_ops` / `<#>`), PG17 + pgvector >= 0.8.0
         capability guard, and max(active, estimated_candidate) * 3 disk pre-flight gate.
"""
import contextlib
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import uuid

SCHEMA_V2_SQL = Path(__file__).resolve().parent / 'pg_schema_v2.sql'
DISTANCE_SPEC = {'opclass': 'halfvec_ip_ops', 'op': '<#>', 'pg_type': 'halfvec', 'dim': 768}
_RID_RE = re.compile(r'^[0-9a-f]{16}$')


def _clean_copy(text):
    """Lossless PostgreSQL COPY text format escaping (preserves verbatim newlines, tabs, CR, backslashes)."""
    if not text:
        return ''
    return (text.replace('\\', '\\\\')
                .replace('\t', '\\t')
                .replace('\r', '\\r')
                .replace('\n', '\\n'))


def v2_partition_name(rp, rid):
    if not _RID_RE.fullmatch(rid):
        rp.refuse('release_invalid', f'invalid release_id for partition name: {rid!r}')
    return f'corpus_chunks_v2_{rid}'


def authority_tier_for(path, source_class):
    if path.startswith(('palantir/docs/', 'anthropic/docs/', 'official/')):
        return 1
    if path.startswith(('anthropic/writing/', 'palantir/blog/')):
        return 2
    if path.startswith(('palantir/talks/', 'theory/', 'youtube/palantirdev/')):
        return 3
    if path.startswith('youtube/'):
        return 4
    return 1 if source_class == 'documentation' else (2 if source_class in ('writing', 'blog') else 3)


def check_disk_preflight(rp, mounts, active_bytes, candidate_est_bytes,
                         wal_bytes=512 * 1024 * 1024, cache_bytes=350 * 1024 * 1024, scratch_bytes=0):
    """Round 4 SF-06 disk pre-flight: max(active, estimated_candidate) * 3 + WAL + cache + scratch per mount."""
    base = max(int(active_bytes), int(candidate_est_bytes))
    required = 3 * base + int(wal_bytes) + int(cache_bytes) + int(scratch_bytes)
    report = {}
    for mount in mounts:
        usage = shutil.disk_usage(mount)
        free, total = int(usage.free), int(usage.total)
        floor = max(required, int(0.15 * total))
        report[str(mount)] = {'free': free, 'total': total, 'required': required, 'floor': floor}
        if free < required:
            rp.refuse('insufficient_disk', f'mount={mount} free={free} required={required} (3x max(active,candidate)+wal+cache+scratch)')
    return report


def pg_check_capabilities(rp, cmd):
    """Assert PG17+, pgvector >= 0.8.0, and HNSW GUCs after loading vector library (SF-03)."""
    sql = (
        "SELECT '[0]'::vector;\n"
        "SELECT current_setting('server_version_num')::int, "
        "COALESCE((SELECT extversion FROM pg_extension WHERE extname = 'vector'), ''), "
        "(SELECT count(*) FROM pg_settings WHERE name IN ('hnsw.ef_search','hnsw.iterative_scan','hnsw.max_scan_tuples'));\n"
    )
    rows = [r for r in rp.parse_rows(rp.run_psql(cmd, sql)) if len(r) >= 3]
    if not rows:
        rp.refuse('psql_failed', 'capability probe returned no row')
    pg_ver, ext_ver, guc_cnt = int(rows[-1][0]), rows[-1][1], int(rows[-1][2])
    if pg_ver < 170000:
        rp.refuse('pg_version_unsupported', f'expected >=170000, got {pg_ver}')
    parts = re.split(r'[^0-9]+', ext_ver)
    maj = int(parts[0]) if parts and parts[0].isdigit() else 0
    min_ = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
    if (maj, min_) < (0, 8):
        rp.refuse('pgvector_unsupported', f'expected >=0.8.0, got {ext_ver!r}')
    if guc_cnt < 3:
        rp.refuse('pgvector_guc_missing', f'expected 3 hnsw GUCs, got {guc_cnt}')
    return {'server_version_num': pg_ver, 'pgvector_version': ext_ver, 'hnsw_gucs': guc_cnt}


def pg_probe_release_v2(rp, cmd, rid):
    """Independent v1/v2 catalog probe (MF-01: never confuses v1 existence with v2 partition)."""
    part = f'corpus_chunks_v2_{rid}' if _RID_RE.fullmatch(rid) else ''
    sql = (
        "SELECT "
        "COALESCE((SELECT format_type(atttypid, atttypmod) FROM pg_attribute "
        "WHERE attrelid = to_regclass('corpus_chunks') AND attname = 'embedding' AND attnum > 0 AND NOT attisdropped), ''), "
        "CASE WHEN to_regclass('corpus_releases') IS NULL THEN '0' ELSE "
        "(xpath('/row/c/text()', query_to_xml(format('SELECT count(*) AS c FROM corpus_releases WHERE release_id = %L', "
        f"{rp.sql_str(rid)}), false, true, '')))[1]::text END, "
        "CASE WHEN to_regclass('corpus_chunks_v2') IS NULL THEN '0' ELSE "
        "(SELECT count(*)::text FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid "
        "WHERE i.inhparent = to_regclass('corpus_chunks_v2') AND c.relname = "
        f"{rp.sql_str(part)}) END, "
        "CASE WHEN to_regclass('corpus_chunks') IS NULL THEN '0' ELSE "
        "(xpath('/row/c/text()', query_to_xml(format('SELECT count(*) AS c FROM corpus_chunks WHERE release_id = %L LIMIT 1', "
        f"{rp.sql_str(rid)}), false, true, '')))[1]::text END, "
        "CASE WHEN to_regclass('corpus_chunks_v2') IS NULL THEN '0' ELSE "
        "(xpath('/row/c/text()', query_to_xml(format('SELECT count(*) AS c FROM corpus_chunks_v2 WHERE release_id = %L LIMIT 1', "
        f"{rp.sql_str(rid)}), false, true, '')))[1]::text END;\n"
    )
    rows = rp.parse_rows(rp.run_psql(cmd, sql))
    if not rows or len(rows[0]) < 2:
        rp.refuse('psql_failed', 'unexpected probe response')
    v1_emb = rows[0][0].rsplit('.', 1)[-1]
    rel_exists = int(rows[0][1]) > 0
    v2_attached = len(rows[0]) >= 3 and int(rows[0][2]) > 0
    v1_present = (int(rows[0][3]) > 0) if len(rows[0]) >= 4 else rel_exists
    v2_present = v2_attached and len(rows[0]) >= 5 and int(rows[0][4]) > 0
    return {
        'v1_emb_type': v1_emb, 'release_exists': rel_exists, 'v1_present': v1_present,
        'v2_partition': part or None, 'v2_attached': v2_attached, 'v2_present': v2_present,
    }


def resolve_schema_version(rp, cmd, rid, requested):
    if requested in ('1', '2'):
        return int(requested)
    probe = pg_probe_release_v2(rp, cmd, rid)
    return 2 if (probe['v2_present'] and not probe['v1_present']) else 1


def write_import_v2_sql(rp, out, manifest, index_path, corpus_root=None, enforce_norm=True):
    """Emit atomic detached-partition v2 shadow import SQL (MF-01, MF-03, MF-05, SF-02)."""
    rel = rp.load_tool('release')
    rid = manifest['release_id']
    part = v2_partition_name(rp, rid)
    dim, dtype = manifest['recipe']['dim'], manifest['recipe']['dtype']
    if dim != DISTANCE_SPEC['dim'] or dtype != 'float16':
        rp.refuse('release_invalid', f'v2 requires halfvec(768) float16, got {dtype}({dim})')
    fmt, width, _, _ = rp.DTYPE_SPEC[dtype]
    expected_bytes = dim * width
    manifest_json = json.dumps(manifest, sort_keys=True, ensure_ascii=False, separators=(',', ':'))

    fts_map = {}
    with contextlib.closing(rel.database(index_path, immutable=True)) as db:
        has_fts = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='chunk_fts'").fetchone() is not None
        if has_fts:
            for p, sl, el, hd, bd, cx, qs in db.execute(
                'SELECT path, start_line, end_line, heading, body, context, questions FROM chunk_fts'
            ):
                fts_map[(p, int(sl), int(el))] = (hd or '', bd or '', cx or '', qs or '')

    out.write(
        "BEGIN;\n"
        "SET LOCAL standard_conforming_strings = on;\n"
        "INSERT INTO corpus_releases (release_id, corpus_commit, manifest, v2_lifecycle_state, v2_partition_name, v2_loaded_at) "
        f"VALUES ({rp.sql_str(rid)}, {rp.sql_str(manifest['corpus_commit'])}, {rp.sql_str(manifest_json)}::jsonb, "
        f"'staging', {rp.sql_str(part)}, now()) "
        "ON CONFLICT (release_id) DO UPDATE SET "
        "v2_lifecycle_state = 'staging', v2_partition_name = EXCLUDED.v2_partition_name, v2_loaded_at = now();\n"
        f"CREATE TABLE {part} (LIKE corpus_chunks_v2 INCLUDING DEFAULTS INCLUDING CONSTRAINTS INCLUDING GENERATED);\n"
        f"ALTER TABLE {part} ADD CONSTRAINT {part}_rid_chk CHECK (release_id = {rp.sql_str(rid)});\n"
    )
    with contextlib.closing(rel.database(index_path, immutable=True)) as db:
        out.write("COPY corpus_files_v2 (release_id, path, root, sha256, authority_tier, publisher, channel) FROM STDIN;\n")
        cur = db.execute('SELECT path, root, sha256 FROM files ORDER BY path')
        while batch := cur.fetchmany(512):
            for path, root, sha in batch:
                tier = authority_tier_for(path, '')
                pub = 'Palantir' if path.startswith('palantir/') else ('Anthropic' if path.startswith('anthropic/') else '')
                out.write(f'{rid}\t{_clean_copy(path)}\t{_clean_copy(root)}\t{sha}\t{tier}\t{pub}\t\n')
        out.write("\\.\n")
        out.write(
            f"COPY {part} (release_id, chunk_id, path, root, start_line, end_line, sha256, chunk_sha256, "
            "source_class, authority_tier, heading, body_verbatim, fts_body_text, context_text, questions_text, "
            "chunk_quality, embedding) FROM STDIN;\n"
        )
        file_lines_cache = {}
        cur = db.execute('SELECT id, path, root, start_line, end_line, heading, source_class, sha256, embedding FROM chunks')
        while batch := cur.fetchmany(512):
            for cid, path, root, sl, el, heading, cls, sha, blob in batch:
                vals = rp.unpack_vec(blob, fmt, dim, expected_bytes)
                if enforce_norm:
                    norm = math.sqrt(sum(x * x for x in vals))
                    if abs(norm - 1.0) > 1e-2:
                        rp.refuse('release_invalid', f'embedding L2 norm out of range ({norm:.5f}) for {path}:{sl}-{el}')
                tier = authority_tier_for(path, cls)
                hd_f, bd_f, cx_f, qs_f = fts_map.get((path, int(sl), int(el)), (heading or '', '', '', ''))
                body_v = ''
                if corpus_root is not None:
                    fp = Path(corpus_root) / path
                    if path not in file_lines_cache:
                        if not fp.is_file():
                            rp.refuse('source_missing', f'missing source file for {path}')
                        raw_bytes = fp.read_bytes()
                        if hashlib.sha256(raw_bytes).hexdigest() != sha:
                            rp.refuse('source_hash_mismatch', f'file sha256 drifted from manifest for {path}')
                        try:
                            file_lines_cache[path] = raw_bytes.decode('utf-8').split('\n')
                        except UnicodeDecodeError as e:
                            rp.refuse('source_invalid_utf8', f'{path}: {e}')
                    flines = file_lines_cache[path]
                    if not (1 <= int(sl) <= int(el) <= len(flines)):
                        rp.refuse('source_range_invalid', f'{path}:{sl}-{el} outside {len(flines)} lines')
                    body_v = '\n'.join(flines[int(sl) - 1:int(el)])
                if not bd_f and body_v:
                    bd_f = body_v
                chunk_sha = hashlib.sha256(body_v.encode('utf-8')).hexdigest() if corpus_root is not None else ''
                out.write(
                    f"{rid}\t{int(cid)}\t{_clean_copy(path)}\t{_clean_copy(root)}\t{int(sl)}\t{int(el)}\t{sha}\t{chunk_sha}\t"
                    f"{_clean_copy(cls)}\t{tier}\t{_clean_copy(hd_f)}\t{_clean_copy(body_v)}\t{_clean_copy(bd_f)}\t"
                    f"{_clean_copy(cx_f)}\t{_clean_copy(qs_f)}\t1.0\t{rp.format_vec(vals)}\n"
                )
        out.write("\\.\n")
    if manifest['withdrawn']:
        out.write(
            "INSERT INTO corpus_withdrawn (release_id, path) VALUES "
            + ", ".join(f"({rp.sql_str(rid)}, {rp.sql_str(e['path'])})" for e in manifest['withdrawn'])
            + " ON CONFLICT DO NOTHING;\n"
        )
    out.write(
        "SET LOCAL max_parallel_maintenance_workers = 0;\n"
        f"CREATE INDEX {part}_hnsw_idx ON {part} USING hnsw (embedding {DISTANCE_SPEC['opclass']}) WITH (m = 16, ef_construction = 128);\n"
        f"CREATE INDEX {part}_tsv_gin_idx ON {part} USING gin (tsv);\n"
        f"CREATE INDEX {part}_root_idx ON {part} (root, path);\n"
        f"ANALYZE {part};\n"
        f"REVOKE ALL ON TABLE {part} FROM PUBLIC, corpus_reader;\n"
        f"GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE {part} TO corpus_writer;\n"
        f"ALTER TABLE {part} ENABLE ROW LEVEL SECURITY;\n"
        f"ALTER TABLE {part} FORCE ROW LEVEL SECURITY;\n"
        f"CREATE POLICY {part}_reader_policy ON {part} FOR SELECT TO corpus_reader USING (corpus_is_path_eligible(release_id, path));\n"
        f"CREATE POLICY {part}_writer_all ON {part} FOR ALL TO corpus_writer USING (true) WITH CHECK (true);\n"
        f"ALTER TABLE corpus_chunks_v2 ATTACH PARTITION {part} FOR VALUES IN ({rp.sql_str(rid)});\n"
        "COMMIT;\n"
    )


def cmd_migrate_v2(rp, args):
    cmd = rp.transport_cmd(args)
    rp.run_psql(cmd, "CREATE EXTENSION IF NOT EXISTS vector;\n")
    caps = pg_check_capabilities(rp, cmd)
    rp.run_psql(cmd, SCHEMA_V2_SQL.read_text(encoding='utf-8'))
    print(json.dumps({'ok': True, 'capabilities': caps, 'schema_sql': SCHEMA_V2_SQL.name}, sort_keys=True))
    return 0


def _container_disk_usage(rp, container, path):
    """Measure (free, total) bytes inside a container mount via df -B1 (fail-closed)."""
    import subprocess as _sp
    try:
        proc = _sp.run(
            ['docker', 'exec', container, 'df', '-B1', path],
            capture_output=True, text=True, timeout=15, check=True,
        )
        lines = [l.split() for l in proc.stdout.splitlines() if l.strip()]
        if len(lines) >= 2 and len(lines[-1]) >= 4:
            return int(lines[-1][3]), int(lines[-1][1])
    except (_sp.SubprocessError, OSError, ValueError) as e:
        rp.refuse('disk_unverified', f'cannot measure container {container}:{path}: {e}')
    rp.refuse('disk_unverified', f'unexpected df output for {container}:{path}')


def cmd_import_v2(rp, args, rel_dir, manifest, index_path):
    if args.dry_run:
        write_import_v2_sql(rp, sys.stdout, manifest, index_path, corpus_root=args.corpus_root)
        return 0
    if not args.corpus_root:
        rp.refuse('corpus_root_required', 'pass --corpus-root <dir> so body_verbatim and chunk_sha256 are verified')
    cmd = rp.transport_cmd(args)
    pg_check_capabilities(rp, cmd)
    probe = pg_probe_release_v2(rp, cmd, manifest['release_id'])
    if probe['v2_attached'] or probe['v2_present']:
        print('exists')
        return 0
    if not args.skip_disk_check:
        sq_bytes = index_path.stat().st_size
        # M5 / MF-B: Fail-closed real active PG footprint + estimated candidate + PG volume mount check.
        act_raw = rp.run_psql(
            cmd,
            "SELECT COALESCE(pg_total_relation_size(to_regclass('corpus_chunks')), 0) + "
            "COALESCE((SELECT sum(pg_total_relation_size(i.inhrelid)) FROM pg_inherits i WHERE i.inhparent = to_regclass('corpus_chunks_v2')), 0);\n",
        ).strip()
        if not act_raw.isdigit():
            rp.refuse('disk_unverified', f'unexpected active PG size output: {act_raw!r}')
        active_bytes = int(act_raw) + sq_bytes
        cand_est_bytes = int(manifest['counts']['chunks']) * (DISTANCE_SPEC['dim'] * 2 + 512) * 3 + sq_bytes
        check_disk_preflight(rp, [rel_dir.parent], active_bytes, cand_est_bytes, scratch_bytes=sq_bytes)
        data_dir = rp.run_psql(cmd, "SHOW data_directory;\n").strip()
        if not data_dir:
            rp.refuse('disk_unverified', 'PG SHOW data_directory returned empty')
        required = 3 * max(active_bytes, cand_est_bytes) + 512 * 1024 * 1024 + 350 * 1024 * 1024 + sq_bytes
        if getattr(args, 'container', None):
            free_pg, _ = _container_disk_usage(rp, args.container, data_dir)
            if free_pg < required:
                rp.refuse('insufficient_disk', f'pg_mount={data_dir} free={free_pg} required={required}')
        elif Path(data_dir).is_dir():
            check_disk_preflight(rp, [Path(data_dir)], active_bytes, cand_est_bytes, scratch_bytes=sq_bytes)
        else:
            rp.refuse('disk_unverified', f'PG data_directory {data_dir!r} unreachable on host without --container')
    rp.run_psql(cmd, lambda fh: write_import_v2_sql(rp, fh, manifest, index_path, corpus_root=args.corpus_root))
    meta_path = rel_dir / 'v2_meta.json'
    if not meta_path.exists():
        meta = {
            'schema_version': 2,
            'pg_partition': v2_partition_name(rp, manifest['release_id']),
            'distance_op': DISTANCE_SPEC['op'],
            'opclass': DISTANCE_SPEC['opclass'],
            'dim': DISTANCE_SPEC['dim'],
            'ruling_snapshot_at': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'ruling_ttl_hours': 24,
        }
        fd, tmp = tempfile.mkstemp(prefix='.v2_meta-', dir=rel_dir)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                json.dump(meta, f, sort_keys=True, indent=2)
                f.write('\n')
                f.flush()
                os.fchmod(f.fileno(), 0o644)
                os.fsync(f.fileno())
            os.replace(tmp, meta_path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    return 0


def cmd_reconcile_v2(rp, args, manifest, index_path, cmd, rid, probe):
    if not probe['v2_attached'] or not probe['v2_present']:
        rp.refuse('release_missing', f'{rid} (schema_version=2)')
    part = v2_partition_name(rp, rid)
    sq_files, sq_chunks, sq_id, selected = rp.select_queries(index_path, manifest, args.queries)
    withdrawn_paths = [x['path'] for x in manifest['withdrawn']]
    rid_sql = rp.sql_str(rid)
    meta_sql = (
        f"BEGIN;\nSELECT 'counts', (SELECT count(*) FROM corpus_files_v2 WHERE release_id = {rid_sql}),"
        f" (SELECT count(*) FROM corpus_chunks_v2 WHERE release_id = {rid_sql}),"
        f" (SELECT count(*) FROM corpus_withdrawn WHERE release_id = {rid_sql});\n"
        f"SELECT 'id', path, start_line, end_line, sha256 FROM corpus_chunks_v2 WHERE release_id = {rid_sql}"
        " ORDER BY path COLLATE \"C\", start_line, end_line;\n"
        "SET LOCAL ROLE corpus_reader;\n"
        f"SELECT 'reader_files', count(*) FROM corpus_files_v2 f WHERE f.release_id = {rid_sql} AND NOT corpus_is_path_eligible(f.release_id, f.path);\n"
        f"SELECT 'reader_chunks', count(*) FROM corpus_chunks_v2 c WHERE c.release_id = {rid_sql} AND NOT corpus_is_path_eligible(c.release_id, c.path);\n"
        "COMMIT;\n"
    )
    pg_counts = {'files': -1, 'chunks': -1, 'withdrawn': -1}
    pg_id_rows, reader_files, reader_chunks = [], -1, -1
    for cols in rp.parse_rows(rp.run_psql(cmd, meta_sql)):
        if cols[0] == 'counts':
            pg_counts = {'files': int(cols[1]), 'chunks': int(cols[2]), 'withdrawn': int(cols[3])}
        elif cols[0] == 'id':
            pg_id_rows.append((cols[1], int(cols[2]), int(cols[3]), cols[4]))
        elif cols[0] == 'reader_files':
            reader_files = int(cols[1])
        elif cols[0] == 'reader_chunks':
            reader_chunks = int(cols[1])
    pg_id = rp.hash_identity(pg_id_rows)

    child_denied = False
    try:
        rp.run_psql(cmd, f"BEGIN;\nSET LOCAL ROLE corpus_reader;\nSELECT count(*) FROM {part};\nCOMMIT;\n")
    except rp.Refusal as e:
        child_denied = 'permission denied' in str(e).lower()

    col_type = f"{DISTANCE_SPEC['pg_type']}({DISTANCE_SPEC['dim']})"
    op = DISTANCE_SPEC['op']
    recall_vals = []
    if selected:
        def write_q(fh):
            fh.write("BEGIN;\nSET LOCAL enable_indexscan = off;\nSET LOCAL enable_bitmapscan = off;\nSET LOCAL enable_indexonlyscan = off;\n")
            for qid, (_, _, _, _, vals) in enumerate(selected):
                vx = f"{rp.sql_str(rp.format_vec(vals))}::{col_type}"
                fh.write(f"SELECT 'exact', {qid}, path, start_line, end_line FROM corpus_chunks_v2 WHERE release_id = {rid_sql} ORDER BY embedding {op} {vx}, path COLLATE \"C\", start_line LIMIT 10;\n")
            fh.write("COMMIT;\nBEGIN;\nSET LOCAL enable_seqscan = off;\nSET LOCAL hnsw.iterative_scan = 'relaxed_order';\nSET LOCAL hnsw.ef_search = 100;\n")
            for qid, (_, _, _, _, vals) in enumerate(selected):
                vx = f"{rp.sql_str(rp.format_vec(vals))}::{col_type}"
                fh.write(f"SELECT 'hnsw', {qid}, path, start_line, end_line FROM corpus_chunks_v2 WHERE release_id = {rid_sql} ORDER BY embedding {op} {vx} LIMIT 10;\n")
            fh.write("COMMIT;\n")
        exact_m, hnsw_m = {}, {}
        for cols in rp.parse_rows(rp.run_psql(cmd, write_q)):
            tag, qid, key = cols[0], int(cols[1]), (cols[2], int(cols[3]), int(cols[4]))
            (exact_m if tag == 'exact' else hnsw_m).setdefault(qid, set()).add(key)
        for qid in range(len(selected)):
            ex = exact_m.get(qid, set())
            recall_vals.append(len(ex & hnsw_m.get(qid, set())) / len(ex) if ex else 1.0)

    probe_vec = f"{rp.sql_str(rp.format_vec(selected[0][4]))}::{col_type}" if selected else f"'[{','.join(['0']*768)}]'::{col_type}"
    exp_out = rp.run_psql(cmd, f"EXPLAIN (FORMAT JSON) SELECT chunk_id FROM corpus_chunks_v2 WHERE release_id = {rid_sql} ORDER BY embedding {op} {probe_vec} LIMIT 5;\n")
    pruned_ok = part in exp_out

    # M4: Verify verbatim chunk_sha256 populated across ENTIRE partition & byte-matches on deterministic sample.
    csha_rows = rp.parse_rows(rp.run_psql(
        cmd,
        f"SELECT (SELECT count(*) FROM corpus_chunks_v2 WHERE release_id = {rid_sql} AND length(chunk_sha256) <> 64), "
        f"(SELECT count(*) FROM (SELECT chunk_sha256, body_verbatim FROM corpus_chunks_v2 WHERE release_id = {rid_sql} ORDER BY chunk_id LIMIT 200) s "
        f"WHERE length(chunk_sha256) = 64 AND encode(sha256(convert_to(body_verbatim, 'UTF8')), 'hex') <> chunk_sha256);\n",
    ))
    missing_csha = int(csha_rows[0][0]) if csha_rows else -1
    bad_csha = int(csha_rows[0][1]) if csha_rows else -1
    verbatim_ok = (missing_csha == 0 and bad_csha == 0)

    m_counts = {'files': manifest['counts']['files'], 'chunks': manifest['counts']['chunks'], 'withdrawn': len(withdrawn_paths)}
    identity_ok = sq_id == pg_id
    counts_ok = (pg_counts['files'] == sq_files == m_counts['files']
                 and pg_counts['chunks'] == sq_chunks == m_counts['chunks'])
    reader_ok = (reader_files == 0 and reader_chunks == 0 and child_denied)
    mean_recall = round(sum(recall_vals) / len(recall_vals), 4) if recall_vals else 1.0
    overall_ok = identity_ok and counts_ok and reader_ok and pruned_ok and verbatim_ok and mean_recall >= 0.98
    if overall_ok:
        rp.run_psql(cmd, f"UPDATE corpus_releases SET v2_lifecycle_state = 'validated' WHERE release_id = {rid_sql} AND v2_lifecycle_state IN ('staging', 'validated');\n")
    report = {
        'release_id': rid, 'schema_version': 2, 'ok': overall_ok,
        'identity': {'ok': identity_ok, 'sqlite': sq_id, 'pg': pg_id},
        'counts': {'ok': counts_ok, 'manifest': m_counts, 'sqlite': {'files': sq_files, 'chunks': sq_chunks}, 'pg': pg_counts},
        'reader': {'ok': reader_ok, 'ineligible_files_visible': reader_files, 'ineligible_chunks_visible': reader_chunks, 'child_direct_select_denied': child_denied},
        'verbatim': {'ok': verbatim_ok, 'missing_chunk_sha': missing_csha, 'mismatched_chunk_sha': bad_csha},
        'hnsw_recall_at_10': mean_recall, 'partition_pruned_ok': pruned_ok, 'partition': part,
    }
    print(json.dumps(report, sort_keys=True))
    return 0 if overall_ok else 1


def pg_read_current_v2(rp, cmd):
    cur_rows = rp.parse_rows(rp.run_psql(
        cmd,
        "SELECT release_id, COALESCE(previous, ''), COALESCE(active_schema_version, 1), "
        "COALESCE(previous_schema_version::text, ''), COALESCE(switched_at::text, '') FROM corpus_current;\n",
    ))
    if not cur_rows:
        return None
    r = cur_rows[0]
    return {
        'release_id': r[0], 'previous': r[1] or None,
        'active_schema_version': int(r[2]),
        'previous_schema_version': int(r[3]) if r[3] else None,
        'switched_at': r[4] or None,
    }


def _commit_lifecycle_sql(rp, from_rid, from_sv, to_rid, to_sv, tid):
    state_col_to = 'v2_lifecycle_state' if to_sv == 2 else 'lifecycle_state'
    stmts = [
        f"UPDATE corpus_releases SET lifecycle_state = 'retired' WHERE lifecycle_state = 'previous' AND NOT (release_id = {rp.sql_str(to_rid)} AND {int(to_sv)} = 1);",
        f"UPDATE corpus_releases SET v2_lifecycle_state = 'retired' WHERE v2_lifecycle_state = 'previous' AND NOT (release_id = {rp.sql_str(to_rid)} AND {int(to_sv)} = 2);",
    ]
    if from_rid and from_sv and (from_rid, from_sv) != (to_rid, to_sv):
        state_col_from = 'v2_lifecycle_state' if from_sv == 2 else 'lifecycle_state'
        stmts.append(f"UPDATE corpus_releases SET {state_col_from} = 'previous' WHERE release_id = {rp.sql_str(from_rid)};")
    stmts.append(f"UPDATE corpus_releases SET {state_col_to} = 'active' WHERE release_id = {rp.sql_str(to_rid)};")
    stmts.append(f"UPDATE corpus_transitions SET phase = 'committed', updated_at = now() WHERE transition_id = {rp.sql_str(tid)};")
    return "BEGIN;\n" + "\n".join(stmts) + "\nCOMMIT;\n"


def transition(rp, cmd, op, to_rid, to_sv, releases_dir=None, require_validated=False):
    """Locked 5-step cross-store transition with transactional xact advisory lock + CAS (MF-02, M2)."""
    rel = rp.load_tool('release')
    probe = pg_probe_release_v2(rp, cmd, to_rid)
    if (to_sv == 2 and not probe['v2_present']) or (to_sv == 1 and not probe['v1_present']):
        rp.refuse('release_missing', f'{to_rid} (schema_version={to_sv})')
    pointer_required = releases_dir is not None

    def _body():
        cur = pg_read_current_v2(rp, cmd)
        from_rid = cur['release_id'] if cur else None
        from_sv = cur['active_schema_version'] if cur else None
        from_prev = cur['previous'] if cur else None
        from_prev_sv = cur['previous_schema_version'] if cur else None
        if (from_rid, from_sv) == (to_rid, to_sv):
            return 0
        if require_validated and op == 'switch' and to_sv == 2:
            st = rp.run_psql(cmd, f"SELECT COALESCE(v2_lifecycle_state, '') FROM corpus_releases WHERE release_id = {rp.sql_str(to_rid)};\n").strip()
            if st not in ('validated', 'previous', 'active'):
                rp.refuse('not_validated', f'{to_rid} v2_lifecycle_state={st!r}; run reconcile --schema-version 2 first')
        inflight = rp.run_psql(cmd, "SELECT count(*) FROM corpus_transitions WHERE phase NOT IN ('committed', 'aborted');\n").strip()
        if int(inflight) > 0:
            rp.refuse('drift_detected', 'in-flight transition exists; run recover first')
        tid = str(uuid.uuid4())
        switched_at = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        from_rid_sql = 'NULL' if from_rid is None else rp.sql_str(from_rid)
        from_sv_sql = 'NULL' if from_sv is None else str(int(from_sv))
        from_prev_sql = 'NULL' if from_prev is None else rp.sql_str(from_prev)
        from_prev_sv_sql = 'NULL' if from_prev_sv is None else str(int(from_prev_sv))
        # M2: Single atomic transaction with pg_advisory_xact_lock + CAS check on corpus_current!
        cas_sql = (
            "BEGIN;\n"
            "SELECT pg_advisory_xact_lock(hashtext('corpus_release_transition'));\n"
            "DO $$\n"
            "DECLARE v_cur_rid text; v_cur_sv smallint; v_has boolean;\n"
            "BEGIN\n"
            "  SELECT release_id, active_schema_version INTO v_cur_rid, v_cur_sv FROM corpus_current LIMIT 1;\n"
            "  v_has := FOUND;\n"
            f"  IF ({from_rid_sql}::text IS NULL AND v_has) OR "
            f"     ({from_rid_sql}::text IS NOT NULL AND (NOT v_has OR v_cur_rid IS DISTINCT FROM {from_rid_sql}::text OR v_cur_sv IS DISTINCT FROM {from_sv_sql}::smallint)) THEN\n"
            "    RAISE EXCEPTION 'cas_mismatch: corpus_current changed concurrently';\n"
            "  END IF;\n"
            "END $$;\n"
            f"INSERT INTO corpus_transitions (transition_id, op, from_release_id, from_schema_version, "
            f"from_previous, from_previous_schema_version, to_release_id, to_schema_version, pointer_required, switched_at, phase) VALUES "
            f"({rp.sql_str(tid)}, {rp.sql_str(op)}, {from_rid_sql}, {from_sv_sql}, {from_prev_sql}, {from_prev_sv_sql}, "
            f"{rp.sql_str(to_rid)}, {int(to_sv)}, {'true' if pointer_required else 'false'}, {rp.sql_str(switched_at)}, 'pg_switched');\n"
            "DELETE FROM corpus_current;\n"
            f"INSERT INTO corpus_current (release_id, previous, active_schema_version, previous_schema_version, switched_at) "
            f"VALUES ({rp.sql_str(to_rid)}, {from_rid_sql}, {int(to_sv)}, {from_sv_sql}, {rp.sql_str(switched_at)});\n"
            "COMMIT;\n"
        )
        rp.run_psql(cmd, cas_sql)
        if pointer_required:
            rel._write_pointer_unlocked(Path(releases_dir), to_rid, None, force=(from_rid == to_rid))
            rp.run_psql(cmd, f"UPDATE corpus_transitions SET phase = 'pointer_written', updated_at = now() WHERE transition_id = {rp.sql_str(tid)};\n")
        rp.run_psql(cmd, _commit_lifecycle_sql(rp, from_rid, from_sv, to_rid, to_sv, tid))
        return 0

    lock_ctx = rel.locked(Path(releases_dir), rel.POINTER_LOCK) if pointer_required else contextlib.nullcontext()
    with lock_ctx:
        return _body()


def cmd_recover(rp, args):
    """Idempotent roll-forward / abort crash recovery keyed on (release_id, schema_version) (M1, M3, S7)."""
    cmd = rp.transport_cmd(args)
    rel = rp.load_tool('release')
    releases_dir = Path(args.releases_dir) if args.releases_dir else None
    lock_ctx = rel.locked(releases_dir, rel.POINTER_LOCK) if releases_dir else contextlib.nullcontext()
    with lock_ctx:
        rows = rp.parse_rows(rp.run_psql(
            cmd,
            "SELECT transition_id, op, COALESCE(from_release_id,''), COALESCE(from_schema_version::text,''), "
            "COALESCE(from_previous,''), COALESCE(from_previous_schema_version::text,''), "
            "to_release_id, to_schema_version, phase, pointer_required FROM corpus_transitions "
            "WHERE phase NOT IN ('committed', 'aborted') LIMIT 1;\n",
        ))
        if not rows:
            print(json.dumps({'ok': True, 'recovered': False, 'reason': 'no_inflight_transition'}))
            return 0
        tid, op, from_rid, from_sv_s, from_prev, from_prev_sv_s, to_rid, to_sv_s, phase, ptr_req_s = rows[0][:10]
        from_rid = from_rid or None
        from_sv = int(from_sv_s) if from_sv_s else None
        from_prev = from_prev or None
        from_prev_sv = int(from_prev_sv_s) if from_prev_sv_s else None
        to_sv = int(to_sv_s)
        ptr_req = ptr_req_s in ('t', 'true', '1')
        ptr = rel.pointer(releases_dir) if releases_dir else None
        cur = pg_read_current_v2(rp, cmd)
        cur_pair = (cur['release_id'], cur['active_schema_version']) if cur else (None, None)

        if phase == 'prepared':
            rp.run_psql(cmd, f"UPDATE corpus_transitions SET phase = 'aborted', updated_at = now() WHERE transition_id = {rp.sql_str(tid)};\n")
            print(json.dumps({'ok': True, 'recovered': True, 'action': 'aborted_prepared', 'transition_id': tid}))
            return 0

        # MF-A: Require --releases-dir BEFORE abort OR roll-forward when pointer_required=true!
        if ptr_req and releases_dir is None:
            rp.refuse('releases_dir_required', 'transition requires --releases-dir to synchronize or verify local current.json')

        if args.abort_inflight:
            if from_rid is None:
                rp.refuse('cannot_abort', 'initial switch has no prior release to restore')
            if ptr is not None and ptr.get('release_id') == to_rid and from_rid != to_rid:
                rp.refuse('cannot_abort', 'local pointer already switched to target; roll forward instead')
            fp_sql = 'NULL' if from_prev is None else rp.sql_str(from_prev)
            fpsv_sql = 'NULL' if from_prev_sv is None else str(int(from_prev_sv))
            rp.run_psql(
                cmd,
                "BEGIN;\n"
                "SELECT pg_advisory_xact_lock(hashtext('corpus_release_transition'));\n"
                "DELETE FROM corpus_current;\n"
                f"INSERT INTO corpus_current (release_id, previous, active_schema_version, previous_schema_version, switched_at) "
                f"VALUES ({rp.sql_str(from_rid)}, {fp_sql}, {int(from_sv or 1)}, {fpsv_sql}, now());\n"
                f"UPDATE corpus_transitions SET phase = 'aborted', updated_at = now() WHERE transition_id = {rp.sql_str(tid)};\n"
                "COMMIT;\n",
            )
            print(json.dumps({'ok': True, 'recovered': True, 'action': 'aborted_pg_switched', 'transition_id': tid, 'restored': [from_rid, from_sv or 1]}))
            return 0

        # M3: Mandatory consistency check before rolling forward!
        if cur_pair != (to_rid, to_sv):
            rp.refuse('drift_detected', f'corpus_current={cur_pair} does not match transition target={(to_rid, to_sv)}')
        if ptr_req and releases_dir is None:
            rp.refuse('releases_dir_required', 'transition requires --releases-dir to synchronize local current.json')
        if phase == 'pg_switched' and releases_dir is not None:
            rel._write_pointer_unlocked(releases_dir, to_rid, None, force=(from_rid == to_rid))
        rp.run_psql(cmd, _commit_lifecycle_sql(rp, from_rid, from_sv, to_rid, to_sv, tid))
        print(json.dumps({'ok': True, 'recovered': True, 'action': 'rolled_forward', 'transition_id': tid, 'to': [to_rid, to_sv]}))
        return 0
