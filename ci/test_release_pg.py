import argparse
import ast
import hashlib
import importlib.util
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import sqlite3
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / 'tools/release_pg.py'
RELEASE_TOOL = ROOT / 'tools/release.py'
BUILD_TOOL = ROOT / 'tools/build_embeddings.py'

FAKE_PSQL_SOURCE = r'''
import json
import os
from pathlib import Path
import re
import sys

state_path = Path(os.environ['FAKE_PG_STATE'])
if state_path.exists():
    state = json.loads(state_path.read_text(encoding='utf-8'))
else:
    state = {
        'emb_type': '',
        'rls_enabled': False,
        'releases': {},
        'files': [],
        'chunks': [],
        'withdrawn': [],
        'current': None,
        'calls': [],
    }

sql = sys.stdin.read()
state['calls'].append({'argv': sys.argv[1:], 'len': len(sql)})


def save():
    state_path.write_text(json.dumps(state), encoding='utf-8')


if state.get('fail_rc'):
    save()
    sys.stderr.write(state.get('fail_msg', 'simulated psql error\n'))
    sys.exit(int(state['fail_rc']))


def unquote(s):
    return s.replace("''", "'")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def arg_db():
    argv = sys.argv[1:]
    return argv[argv.index('-d') + 1] if '-d' in argv else ''


# 0. The live tests' administration (_PgScratch): the probe of roles and databases,
#    CREATE DATABASE, DROP DATABASE and DROP ROLE. A role is cluster-wide: it cannot
#    be dropped while a database that still exists holds its grants.
if sql.startswith("SELECT 'role', rolname FROM pg_roles"):
    save()
    for name in state.get('roles', []):
        sys.stdout.write(f"role\t{name}\n")
    for name in state.get('databases', []):
        sys.stdout.write(f"database\t{name}\n")
    sys.exit(0)

admin = re.findall(r'^(?:CREATE DATABASE|DROP DATABASE IF EXISTS|DROP ROLE IF EXISTS) [^;\n]*;$', sql, re.M)
if admin:
    roles = state.setdefault('roles', [])
    databases = state.setdefault('databases', [])
    grants = state.setdefault('grants', [])
    log = state.setdefault('admin', [])
    for stmt in admin:
        m = re.fullmatch(r'(CREATE DATABASE|DROP DATABASE IF EXISTS) "([^"]+)";', stmt)
        if m and m.group(1) == 'CREATE DATABASE':
            if m.group(2) in databases:
                save()
                sys.stderr.write(f'ERROR:  database "{m.group(2)}" already exists\n')
                sys.exit(3)
            databases.append(m.group(2))
        elif m:
            state['databases'] = databases = [d for d in databases if d != m.group(2)]
            state['grants'] = grants = [d for d in grants if d != m.group(2)]
        else:
            role = stmt[len('DROP ROLE IF EXISTS '):-1]
            if role in roles and any(d in databases for d in grants):
                save()
                sys.stderr.write(f'ERROR:  role "{role}" cannot be dropped because some objects depend on it\n')
                sys.exit(3)
            state['roles'] = roles = [r for r in roles if r != role]
        log.append(stmt)
    save()
    sys.exit(0)

# 1. Probe query (import / identity --pg / reconcile / switch / rollback)
if "to_regclass('corpus_chunks')" in sql and "to_regclass('corpus_releases')" in sql:
    m = re.search(r"WHERE release_id = %L',\s*'((?:[^']|'')*)'", sql)
    rid = unquote(m.group(1)) if m else ''
    has = '1' if rid in state['releases'] else '0'
    save()
    sys.stdout.write(f"{state['emb_type']}\t{has}\n")
    sys.exit(0)

# 2. Check corpus_current table existence
if "to_regclass('corpus_current')" in sql:
    save()
    sys.stdout.write(('1' if state['releases'] or state['current'] is not None else '') + '\n')
    sys.exit(0)

# 2b. Check optional v2 schema column (legacy v1 fake DB has none)
if "information_schema.columns" in sql and "active_schema_version" in sql:
    save()
    sys.stdout.write("0\n")
    sys.exit(0)

# 3. Read corpus_current
if "FROM corpus_current;" in sql and "DELETE FROM corpus_current" not in sql:
    save()
    if state['current'] is not None:
        rid, prev = state['current']
        sys.stdout.write(f"{rid}\t{prev or ''}\n")
    sys.exit(0)

# 4. Write corpus_current (switch / rollback)
if "DELETE FROM corpus_current;" in sql:
    m = re.search(
        r"INSERT INTO corpus_current \(release_id, previous\) VALUES \('((?:[^']|'')*)',\s*(NULL|'((?:[^']|'')*)')\);",
        sql,
    )
    if not m:
        save()
        sys.stderr.write('fake_psql: bad corpus_current insert\n')
        sys.exit(1)
    rid = unquote(m.group(1))
    prev = None if m.group(2) == 'NULL' else unquote(m.group(3))
    state['current'] = [rid, prev]
    save()
    sys.exit(0)

# 5. Import transaction
if "COPY corpus_files" in sql and "COPY corpus_chunks" in sql:
    m_emb = re.search(r"embedding\s+((?:halfvec|vector)\(\d+\))", sql)
    if m_emb and not state['emb_type']:
        state['emb_type'] = m_emb.group(1)
    if "ENABLE ROW LEVEL SECURITY" in sql and "CREATE POLICY corpus_chunks_reader_not_withdrawn" in sql:
        state['rls_enabled'] = True
    m_rel = re.search(
        r"INSERT INTO corpus_releases \(release_id, corpus_commit, manifest\) VALUES \('((?:[^']|'')*)',\s*'((?:[^']|'')*)',\s*'((?:[^']|'')*)'::jsonb\);",
        sql,
    )
    if not m_rel:
        save()
        sys.stderr.write('fake_psql: missing corpus_releases insert\n')
        sys.exit(1)
    rid = unquote(m_rel.group(1))
    commit = unquote(m_rel.group(2))
    manifest = json.loads(unquote(m_rel.group(3)))
    state['releases'][rid] = {'corpus_commit': commit, 'manifest': manifest}
    if 'CREATE ROLE corpus_reader' in sql and 'corpus_reader' not in state.setdefault('roles', []):
        state['roles'].append('corpus_reader')
    if 'TO corpus_reader' in sql and arg_db() not in state.setdefault('grants', []):
        state['grants'].append(arg_db())
    lines = sql.splitlines()
    mode = None
    for line in lines:
        if mode is None:
            if line.startswith('COPY corpus_files '):
                mode = 'files'
            elif line.startswith('COPY corpus_chunks '):
                mode = 'chunks'
            elif line.startswith('COPY corpus_withdrawn '):
                mode = 'withdrawn'
        elif line == r'\.':
            mode = None
        else:
            parts = line.split('\t')
            if mode == 'files':
                state['files'].append(parts)
            elif mode == 'chunks':
                state['chunks'].append([
                    parts[0], parts[1], int(parts[2]), int(parts[3]),
                    parts[4], parts[5], json.loads(parts[6]),
                ])
            elif mode == 'withdrawn':
                state['withdrawn'].append(parts)
    save()
    sys.exit(0)

# 6. identity --pg
if "SELECT path, start_line, end_line, sha256 FROM corpus_chunks" in sql:
    m = re.search(r"WHERE release_id = '((?:[^']|'')*)'", sql)
    rid = unquote(m.group(1))
    rows = [c for c in state['chunks'] if c[0] == rid]
    rows.sort(key=lambda c: (c[1].encode('utf-8'), c[2], c[3]))
    save()
    for c in rows:
        sys.stdout.write(f"{c[1]}\t{c[2]}\t{c[3]}\t{c[4]}\n")
    sys.exit(0)

# 7. reconcile meta / identity / reader check
if "SELECT 'counts'," in sql and "SET LOCAL ROLE corpus_reader;" in sql:
    m = re.search(r"FROM corpus_files WHERE release_id = '((?:[^']|'')*)'", sql)
    rid = unquote(m.group(1))
    files = [f for f in state['files'] if f[0] == rid]
    chunks = [c for c in state['chunks'] if c[0] == rid]
    withdrawn = [w for w in state['withdrawn'] if w[0] == rid]
    w_set = {w[1] for w in withdrawn}
    # Parse explicit IN (...) paths if present
    in_paths = set()
    m_in = re.search(r"f\.path IN \(([^)]+)\)", sql)
    if m_in:
        for tok in re.findall(r"'((?:[^']|'')*)'", m_in.group(1)):
            in_paths.add(unquote(tok))
    target_w = w_set | in_paths
    rls_active = bool(state.get('rls_enabled')) and not bool(state.get('break_rls'))
    visible_files = [f for f in files if not (rls_active and f[1] in w_set)]
    visible_chunks = [c for c in chunks if not (rls_active and c[1] in w_set)]
    wf_vis = sum(1 for f in visible_files if f[1] in target_w)
    wc_vis = sum(1 for c in visible_chunks if c[1] in target_w)
    chunks_sorted = sorted(chunks, key=lambda c: (c[1].encode('utf-8'), c[2], c[3]))
    save()
    sys.stdout.write(f"counts\t{len(files)}\t{len(chunks)}\t{len(withdrawn)}\n")
    for c in chunks_sorted:
        sys.stdout.write(f"id\t{c[1]}\t{c[2]}\t{c[3]}\t{c[4]}\n")
    sys.stdout.write(f"reader_files\t{wf_vis}\n")
    sys.stdout.write(f"reader_chunks\t{wc_vis}\n")
    sys.exit(0)

# 8. reconcile vector scans (top10, cls_exact, cls_hnsw)
if "SET LOCAL enable_indexscan = off;" in sql:
    pat = re.compile(
        r"SELECT '(top10|cls_exact|cls_hnsw)', (\d+), path, start_line, end_line.*?"
        r"WHERE release_id = '((?:[^']|'')*)'(?: AND source_class = '((?:[^']|'')*)')? "
        r"ORDER BY embedding <#> '(\[[^\]]*\])'::",
    )
    out_lines = []
    for m in pat.finditer(sql):
        tag, qid, rid, cls, vec_s = m.group(1), int(m.group(2)), unquote(m.group(3)), m.group(4), m.group(5)
        cls = unquote(cls) if cls is not None else None
        q_vec = json.loads(vec_s)
        pool = [c for c in state['chunks'] if c[0] == rid and (cls is None or c[5] == cls)]
        scored = [(dot(c[6], q_vec), c) for c in pool]
        scored.sort(key=lambda item: (-item[0], item[1][1].encode('utf-8'), item[1][2]))
        top = scored[:10]
        if tag == 'top10' and state.get('corrupt_top10') == 'outside':
            out_lines.append(f"top10\t{qid}\tdocs/nonexistent.md\t1\t2\t0.5\n")
            continue
        if tag == 'top10' and state.get('corrupt_top10') == 'low_score':
            # Duplicate lowest-scoring chunk at rank 1 to force score/key failure
            worst = scored[-1]
            top = [(worst[0], worst[1])] * len(top)
        if tag == 'cls_hnsw' and state.get('drop_hnsw'):
            top = top[:1]
        for sc, c in top:
            if tag == 'top10':
                out_lines.append(f"top10\t{qid}\t{c[1]}\t{c[2]}\t{c[3]}\t{sc!r}\n")
            else:
                out_lines.append(f"{tag}\t{qid}\t{c[1]}\t{c[2]}\t{c[3]}\n")
    save()
    sys.stdout.writelines(out_lines)
    sys.exit(0)

# 9. Direct reader check query from tests (e.g. SELECT count(*) FROM corpus_chunks)
if "SET LOCAL ROLE corpus_reader;" in sql and "TEST_READER_COUNTS" in sql:
    m = re.search(r"release_id = '((?:[^']|'')*)'", sql)
    rid = unquote(m.group(1))
    w_set = {w[1] for w in state['withdrawn'] if w[0] == rid}
    rls_active = bool(state.get('rls_enabled')) and not bool(state.get('break_rls'))
    vis_c = [c for c in state['chunks'] if c[0] == rid and not (rls_active and c[1] in w_set)]
    vis_f = [f for f in state['files'] if f[0] == rid and not (rls_active and f[1] in w_set)]
    save()
    sys.stdout.write(f"{len(vis_f)}\t{len(vis_c)}\n")
    sys.exit(0)

save()
sys.stderr.write(f"fake_psql: unhandled SQL: {sql[:120]}\n")
sys.exit(1)
'''


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _norm_vec(raw):
    mag = math.sqrt(sum(x * x for x in raw))
    return [x / mag for x in raw]


def _pack_vec(vals, dtype):
    fmt = 'e' if dtype == 'float16' else 'f'
    return struct.pack(f'{len(vals)}{fmt}', *vals)


def fixture(directory, *, dtype='float16', dim=8, withdrawn_paths=('docs/c.md',)):
    """Build a valid sealed release in directory using tools/release.py and return its path."""
    out_dir = Path(directory)
    out_dir.mkdir(parents=True, exist_ok=True)
    release_mod = _load_mod('corpus_release_fixture', RELEASE_TOOL)
    build_mod = _load_mod('corpus_build_fixture', BUILD_TOOL)
    with tempfile.TemporaryDirectory() as scratch:
        scratch_dir = Path(scratch)
        corpus = scratch_dir / 'corpus'
        (corpus / 'tools').mkdir(parents=True)
        (corpus / 'docs').mkdir(parents=True)
        (corpus / 'tools/build_embeddings.py').write_text(
            'VALID_ROOTS = ("docs",)\n'
            'def discover_files(root, roots):\n'
            '    return [("docs", "docs/a.md", {}, {}), ("docs", "docs/b.md", {}, {}), ("docs", "docs/c.md", {}, {})]\n',
            encoding='utf-8',
        )
        file_texts = {
            'docs/a.md': '# Alpha\nalpha content line 1\nalpha content line 2\n',
            'docs/b.md': '# Beta\nbeta blog entry 1\nbeta blog entry 2\n',
            'docs/c.md': '# Gamma\ngamma withdrawn text 1\ngamma withdrawn text 2\n',
        }
        shas = {}
        sums_lines = []
        for rel_path, text in sorted(file_texts.items()):
            p = corpus / rel_path
            p.write_text(text, encoding='utf-8')
            sha = hashlib.sha256(text.encode('utf-8')).hexdigest()
            shas[rel_path] = sha
            sums_lines.append(f'{sha}  ./{rel_path}\n')
        (corpus / 'SHA256SUMS').write_text(''.join(sums_lines), encoding='utf-8')
        for git_args in (
            ('init', '-q'),
            ('config', 'user.name', 'Test'),
            ('config', 'user.email', 'test@example.invalid'),
            ('add', '.'),
            ('commit', '-qm', 'fixture'),
        ):
            subprocess.run(['git', '-C', str(corpus), *git_args], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        src_db = scratch_dir / 'source.sqlite'
        conn = build_mod.init_db(src_db, model='test-embed', dim=dim, dtype=dtype)
        try:
            conn.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('updated_at', '2026-06-01T00:00:00Z')")
            chunk_specs = [
                ('docs/a.md', 1, 10, 'documentation'),
                ('docs/a.md', 11, 20, 'documentation'),
                ('docs/a.md', 21, 30, 'documentation'),
                ('docs/b.md', 1, 10, 'blog'),
                ('docs/b.md', 11, 20, 'blog'),
                ('docs/b.md', 21, 30, 'blog'),
                ('docs/c.md', 1, 10, 'documentation'),
                ('docs/c.md', 11, 20, 'documentation'),
            ]
            counts = {}
            for path, _, _, _ in chunk_specs:
                counts[path] = counts.get(path, 0) + 1
            for path in sorted(file_texts):
                conn.execute(
                    'INSERT INTO files(path, root, sha256, line_count, chunk_count, indexed_at) VALUES (?,?,?,?,?,?)',
                    (path, 'docs', shas[path], 30, counts[path], '2026-06-01T00:00:00Z'),
                )
            for idx, (path, s_line, e_line, cls) in enumerate(chunk_specs):
                raw = [0.05 * ((idx + j) % 5) for j in range(dim)]
                raw[idx % dim] += 1.5
                raw[(idx + 1) % dim] += 0.35 * ((idx % 3) + 1)
                vec = _norm_vec(raw)
                blob = _pack_vec(vec, dtype)
                conn.execute(
                    'INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256, preview, embedding)'
                    ' VALUES (?,?,?,?,?,?,?,?,?,?)',
                    (path, 'docs', s_line, e_line, f'H{idx}', cls, '2026-06-01', shas[path], f'preview {idx}', blob),
                )
            conn.commit()
        finally:
            conn.close()

        rulings_path = None
        if withdrawn_paths:
            rulings_path = scratch_dir / 'rulings.jsonl'
            lines = [
                json.dumps({'item': f'item-{i}', 'path': p, 'ruling': 'withdraw', 'reason': 'fixture'})
                for i, p in enumerate(withdrawn_paths)
            ]
            rulings_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')

        ns = argparse.Namespace(
            corpus=str(corpus),
            index=str(src_db),
            out=str(out_dir),
            built_at=None,
            eval=None,
            parent=None,
            rulings=str(rulings_path) if rulings_path else None,
        )
        buf = io.StringIO()
        with mock.patch('sys.stdout', buf):
            release_mod.build(ns)
        rid = buf.getvalue().strip()
        return out_dir / rid


READER_ROLE = 'corpus_reader'


class _PgScratch:
    """The scratch databases of a live test and the role its imports create.

    _scratch_setup reads which roles named corpus_reader and which databases exist,
    creates two databases under names no database holds, and registers their drops;
    when the role did not exist it first registers the role's drop. Cleanups run last
    in, first out, pass, failure or error, so the databases, which hold the role's
    grants and policies, are dropped before the role, which is cluster-wide and would
    outlive them. A role or database that existed before the test is never dropped.
    A subclass sets psql_prefix (and psql_env) before calling _scratch_setup.
    """

    psql_prefix = None
    psql_env = None

    def _psql_admin(self, sql, db='postgres'):
        p = subprocess.run(
            [*self.psql_prefix, '-U', 'postgres', '-d', db, '-v', 'ON_ERROR_STOP=1', '-AtqX', '-F', '\t'],
            input=sql, capture_output=True, text=True, env=self.psql_env,
        )
        if p.returncode != 0:
            self.fail(f'psql -d {db} exited {p.returncode}: {p.stderr.strip()}')
        return p.stdout

    def _scratch_setup(self):
        roles, databases = set(), set()
        probe = self._psql_admin(
            f"SELECT 'role', rolname FROM pg_roles WHERE rolname = '{READER_ROLE}';\n"
            "SELECT 'database', datname FROM pg_database;\n"
        )
        for line in probe.splitlines():
            kind, _, name = line.partition('\t')
            (roles if kind == 'role' else databases).add(name)
        if READER_ROLE not in roles:
            self.addCleanup(self._drop_role, READER_ROLE)
        base, n = f'corpus_test_{os.getpid()}', 0
        while base in databases or f'{base}_restore' in databases:
            n += 1
            base = f'corpus_test_{os.getpid()}_{n}'
        self.db1, self.db2 = base, f'{base}_restore'
        for db in (self.db1, self.db2):
            self._psql_admin(f'CREATE DATABASE "{db}";\n')
            self.addCleanup(self._drop_db, db)

    def _drop_db(self, db):
        self._psql_admin(
            f"SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '{db}';\n"
            f'DROP DATABASE IF EXISTS "{db}";\n'
        )

    def _drop_role(self, role):
        self._psql_admin(f'DROP ROLE IF EXISTS {role};\n')


class OfflinePgImportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.tmp_path = Path(self.tmp.name)
        self.state_path = self.tmp_path / 'fake_pg_state.json'
        self.fake_psql = self.tmp_path / 'fake_psql.py'
        self.fake_psql.write_text(f'#!{sys.executable}\n' + FAKE_PSQL_SOURCE, encoding='utf-8')
        os.chmod(self.fake_psql, 0o755)

    def run_tool(self, *args, use_fake=True, extra_env=None):
        env = {k: v for k, v in os.environ.items() if k not in ('CORPUS_PG_TEST', 'CORPUS_PSQL', 'FAKE_PG_STATE')}
        if use_fake:
            env['CORPUS_PSQL'] = str(self.fake_psql)
            env['FAKE_PG_STATE'] = str(self.state_path)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            [sys.executable, '-I', '-B', str(TOOL), *map(str, args)],
            capture_output=True, text=True, env=env,
        )

    def read_state(self):
        return json.loads(self.state_path.read_text(encoding='utf-8'))

    def write_state(self, state):
        self.state_path.write_text(json.dumps(state), encoding='utf-8')

    def test_manifest_reading(self):
        rel_dir = fixture(self.tmp_path / 'rel1')
        parent_before = sorted(p.name for p in rel_dir.parent.iterdir())
        files_before = [(p.name, p.stat().st_mtime_ns) for p in sorted(rel_dir.iterdir())]

        # Valid identity matches exact SHA-256 formula and writes nothing in or beside the release
        r = self.run_tool('identity', rel_dir, use_fake=False)
        self.assertEqual(r.returncode, 0, r.stderr)
        with sqlite3.connect(rel_dir / 'index.sqlite') as db:
            rows = sorted(db.execute('SELECT path, start_line, end_line, sha256 FROM chunks'),
                          key=lambda x: (x[0].encode('utf-8'), x[1], x[2]))
        expected = hashlib.sha256(''.join(f'{a}\t{b}\t{c}\t{d}\n' for a, b, c, d in rows).encode()).hexdigest()
        self.assertEqual(r.stdout.strip(), expected)
        self.assertEqual(parent_before, sorted(p.name for p in rel_dir.parent.iterdir()))
        self.assertEqual(files_before, [(p.name, p.stat().st_mtime_ns) for p in sorted(rel_dir.iterdir())])

        # Invalid directory (non-release) -> release_invalid, exit 2
        bad = self.run_tool('identity', ROOT / 'ci', use_fake=False)
        self.assertEqual(bad.returncode, 2)
        self.assertIn('release_pg: release_invalid:', bad.stderr)

        # Tampered index.sqlite -> release_invalid, exit 2
        tampered = self.tmp_path / 'tampered' / rel_dir.name
        shutil.copytree(rel_dir, tampered)
        os.chmod(tampered / 'index.sqlite', 0o644)
        with (tampered / 'index.sqlite').open('r+b') as fh:
            fh.seek(100)
            b = fh.read(1)
            fh.seek(100)
            fh.write(bytes([b[0] ^ 1]))
        r_bad = self.run_tool('import', '--dry-run', tampered, use_fake=False)
        self.assertEqual(r_bad.returncode, 2)
        self.assertIn('release_pg: release_invalid:', r_bad.stderr)

        # Path containing tab/backslash -> release_invalid on import
        unsafe_rel = fixture(self.tmp_path / 'unsafe', withdrawn_paths=())
        os.chmod(unsafe_rel / 'index.sqlite', 0o644)
        os.chmod(unsafe_rel / 'manifest.json', 0o644)
        with sqlite3.connect(unsafe_rel / 'index.sqlite') as db:
            db.execute("UPDATE chunks SET path = 'docs/bad\\path.md' WHERE id = 1")
            db.commit()
        rel_mod = _load_mod('rel_rehash', RELEASE_TOOL)
        m = json.loads((unsafe_rel / 'manifest.json').read_text(encoding='utf-8'))
        m['index']['bytes'] = (unsafe_rel / 'index.sqlite').stat().st_size
        m['index']['sha256'] = rel_mod.digest(unsafe_rel / 'index.sqlite')
        new_id = rel_mod.release_id(m)
        m['release_id'] = new_id
        (unsafe_rel / 'manifest.json').write_bytes(rel_mod.encoded(m))
        renamed = unsafe_rel.parent / new_id
        unsafe_rel.rename(renamed)
        r_unsafe = self.run_tool('import', '--dry-run', renamed, use_fake=False)
        self.assertEqual(r_unsafe.returncode, 2)
        self.assertIn('release_pg: release_invalid:', r_unsafe.stderr)

        # Missing transport -> no_transport, exit 2
        for cmd_args in (
            ('import', rel_dir),
            ('identity', '--pg', rel_dir.name),
            ('reconcile', rel_dir),
            ('switch', rel_dir.name),
            ('rollback',),
        ):
            r_nt = self.run_tool(*cmd_args, use_fake=False)
            self.assertEqual(r_nt.returncode, 2, cmd_args)
            self.assertIn('release_pg: no_transport:', r_nt.stderr)

    def test_sql_generation(self):
        rel_dir = fixture(self.tmp_path / 'rel16')
        r = self.run_tool('import', '--dry-run', rel_dir, use_fake=False)
        self.assertEqual(r.returncode, 0, r.stderr)
        sql = r.stdout
        for snippet in (
            'BEGIN;',
            'CREATE EXTENSION IF NOT EXISTS vector;',
            'CREATE ROLE corpus_reader NOLOGIN;',
            'CREATE TABLE IF NOT EXISTS corpus_releases',
            'CREATE TABLE IF NOT EXISTS corpus_files',
            'CREATE TABLE IF NOT EXISTS corpus_chunks',
            'embedding halfvec(8) NOT NULL',
            'CREATE TABLE IF NOT EXISTS corpus_withdrawn',
            'CREATE TABLE IF NOT EXISTS corpus_current',
            'corpus_current_one_row',
            'USING hnsw (embedding halfvec_ip_ops)',
            'GRANT SELECT ON corpus_releases, corpus_files, corpus_chunks, corpus_withdrawn, corpus_current TO corpus_reader;',
            'ALTER TABLE corpus_files ENABLE ROW LEVEL SECURITY;',
            'ALTER TABLE corpus_chunks ENABLE ROW LEVEL SECURITY;',
            'CREATE POLICY corpus_files_reader_not_withdrawn',
            'CREATE POLICY corpus_chunks_reader_not_withdrawn',
            'INSERT INTO corpus_releases',
            'COPY corpus_files',
            'COPY corpus_chunks',
            'COPY corpus_withdrawn',
            f'{rel_dir.name}\tdocs/c.md\n',
            'COMMIT;',
        ):
            self.assertIn(snippet, sql)

        # Float32 release uses vector(dim) and vector_ip_ops
        rel32 = fixture(self.tmp_path / 'rel32', dtype='float32', dim=4, withdrawn_paths=())
        r32 = self.run_tool('import', '--dry-run', rel32, use_fake=False)
        self.assertEqual(r32.returncode, 0, r32.stderr)
        self.assertIn('embedding vector(4) NOT NULL', r32.stdout)
        self.assertIn('USING hnsw (embedding vector_ip_ops)', r32.stdout)

        # Live-style import through fake psql: CORPUS_PSQL wins over --container, 2 calls (probe + txn), then repeat -> exists (1 call)
        r_imp = self.run_tool('import', rel_dir, '--container', 'unused-container', '--db', 'custom_db')
        self.assertEqual(r_imp.returncode, 0, r_imp.stderr)
        self.assertEqual(r_imp.stdout, '')
        st = self.read_state()
        self.assertEqual(len(st['calls']), 2)
        self.assertEqual(st['calls'][0]['argv'], ['-U', 'postgres', '-d', 'custom_db', '-v', 'ON_ERROR_STOP=1', '-AtqX', '-F', '\t'])
        self.assertEqual(len(st['chunks']), 8)
        self.assertEqual(len(st['files']), 3)
        self.assertEqual(st['withdrawn'], [[rel_dir.name, 'docs/c.md']])

        r_again = self.run_tool('import', rel_dir)
        self.assertEqual(r_again.returncode, 0, r_again.stderr)
        self.assertEqual(r_again.stdout.strip(), 'exists')
        self.assertEqual(len(self.read_state()['calls']), 3)

        # Dim/dtype mismatch refused as release_invalid BEFORE any row is inserted
        r_mis = self.run_tool('import', rel32)
        self.assertEqual(r_mis.returncode, 2)
        self.assertIn('release_pg: release_invalid:', r_mis.stderr)
        self.assertNotIn(rel32.name, self.read_state()['releases'])

        # Failed psql command refuses with psql_failed, exit 2
        st = self.read_state()
        st['fail_rc'] = 3
        st['fail_msg'] = 'ERROR: boom\n'
        self.write_state(st)
        r_fail = self.run_tool('identity', '--pg', rel_dir.name)
        self.assertEqual(r_fail.returncode, 2)
        self.assertIn('release_pg: psql_failed:', r_fail.stderr)
        self.assertIn('ERROR: boom', r_fail.stderr)

    def test_reconcile_with_fake_psql(self):
        rel_dir = fixture(self.tmp_path / 'rel')
        # Reconcile before import -> release_missing, exit 2
        r_miss = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_miss.returncode, 2)
        self.assertIn('release_pg: release_missing:', r_miss.stderr)

        # Bad --queries (< 2) -> release_invalid, exit 2
        r_q = self.run_tool('reconcile', rel_dir, '--queries', '1')
        self.assertEqual(r_q.returncode, 2)
        self.assertIn('release_pg: release_invalid:', r_q.stderr)

        self.assertEqual(self.run_tool('import', rel_dir).returncode, 0)
        parent_before = sorted(p.name for p in rel_dir.parent.iterdir())
        files_before = sorted(p.name for p in rel_dir.iterdir())

        # Trigger scale_warning on stderr and verify stdout remains pure JSON
        r_ok = self.run_tool('reconcile', rel_dir, '--queries', '3',
                             extra_env={'CORPUS_VECTOR_WARN_CHUNKS': '1'})
        self.assertEqual(r_ok.returncode, 0, r_ok.stderr)
        self.assertIn('scale_warning', r_ok.stderr)
        data = json.loads(r_ok.stdout)
        self.assertTrue(data['ok'])
        self.assertTrue(data['identity']['ok'])
        self.assertTrue(data['counts']['ok'])
        self.assertTrue(data['top10']['ok'])
        self.assertEqual(data['top10']['queries'], 6)  # 3 documentation + 3 blog
        self.assertEqual(data['top10']['identical'], 6)
        self.assertTrue(data['reader']['ok'])
        self.assertEqual(data['recall_by_class']['documentation']['recall'], 1.0)
        self.assertEqual(data['recall_by_class']['blog']['recall'], 1.0)
        self.assertEqual(parent_before, sorted(p.name for p in rel_dir.parent.iterdir()))
        self.assertEqual(files_before, sorted(p.name for p in rel_dir.iterdir()))

        # Low HNSW recall is reported only and still exits 0
        st = self.read_state()
        st['drop_hnsw'] = True
        self.write_state(st)
        r_rec = self.run_tool('reconcile', rel_dir, '--queries', '4')
        self.assertEqual(r_rec.returncode, 0, r_rec.stderr)
        d_rec = json.loads(r_rec.stdout)
        self.assertTrue(d_rec['ok'])
        self.assertLess(d_rec['recall_by_class']['documentation']['recall'], 1.0)
        self.assertEqual(d_rec['recall_by_class']['blog']['queries'], 3)  # n=3 < N=4 -> all 3

        # Top10 outside reader's 20 -> exit 1
        st = self.read_state()
        st['drop_hnsw'] = False
        st['corrupt_top10'] = 'outside'
        self.write_state(st)
        r_bad_top = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_bad_top.returncode, 1)
        d_bad_top = json.loads(r_bad_top.stdout)
        self.assertFalse(d_bad_top['top10']['ok'])
        self.assertFalse(d_bad_top['ok'])

        # Top10 low-score/duplicate row -> exit 1
        st = self.read_state()
        st['corrupt_top10'] = 'low_score'
        self.write_state(st)
        r_low = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_low.returncode, 1)
        self.assertFalse(json.loads(r_low.stdout)['top10']['ok'])

        # Identity mismatch -> exit 1
        st = self.read_state()
        st['corrupt_top10'] = None
        st['chunks'][0][4] = '0' * 64
        self.write_state(st)
        r_bad_id = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_bad_id.returncode, 1)
        d_bad_id = json.loads(r_bad_id.stdout)
        self.assertFalse(d_bad_id['identity']['ok'])
        self.assertTrue(d_bad_id['counts']['ok'])

        # Counts mismatch -> exit 1
        st = self.read_state()
        st['files'].pop()
        self.write_state(st)
        r_bad_cnt = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_bad_cnt.returncode, 1)
        self.assertFalse(json.loads(r_bad_cnt.stdout)['counts']['ok'])

    def test_reader_denied_withdrawn(self):
        rel_dir = fixture(self.tmp_path / 'rel')
        self.assertEqual(self.run_tool('import', rel_dir).returncode, 0)

        # With RLS active, corpus_reader sees 0 withdrawn rows and sees non-withdrawn rows
        r_ok = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_ok.returncode, 0, r_ok.stderr)
        d_ok = json.loads(r_ok.stdout)
        self.assertTrue(d_ok['reader']['ok'])
        self.assertEqual(d_ok['reader']['withdrawn_files_visible'], 0)
        self.assertEqual(d_ok['reader']['withdrawn_chunks_visible'], 0)

        # Direct check via fake psql: 2 non-withdrawn files, 6 non-withdrawn chunks visible to corpus_reader
        env = dict(os.environ, FAKE_PG_STATE=str(self.state_path))
        p = subprocess.run(
            [str(self.fake_psql)],
            input=f"BEGIN; SET LOCAL ROLE corpus_reader; -- TEST_READER_COUNTS release_id = '{rel_dir.name}'; COMMIT;\n",
            capture_output=True, text=True, env=env,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.strip(), '2\t6')

        # If RLS is broken so corpus_reader sees withdrawn rows, reconcile fails with exit 1
        st = self.read_state()
        st['break_rls'] = True
        self.write_state(st)
        r_fail = self.run_tool('reconcile', rel_dir)
        self.assertEqual(r_fail.returncode, 1)
        d_fail = json.loads(r_fail.stdout)
        self.assertFalse(d_fail['reader']['ok'])
        self.assertEqual(d_fail['reader']['withdrawn_files_visible'], 1)
        self.assertEqual(d_fail['reader']['withdrawn_chunks_visible'], 2)

    def test_switch_and_rollback(self):
        r1 = fixture(self.tmp_path / 'r1', withdrawn_paths=('docs/c.md',))
        r2 = fixture(self.tmp_path / 'r2', withdrawn_paths=('docs/b.md',))
        self.assertNotEqual(r1.name, r2.name)
        self.assertEqual(self.run_tool('import', r1).returncode, 0)
        self.assertEqual(self.run_tool('import', r2).returncode, 0)

        # identity --pg matches local identity, missing release refuses
        local_id = self.run_tool('identity', r1, use_fake=False).stdout.strip()
        pg_id = self.run_tool('identity', '--pg', r1.name)
        self.assertEqual(pg_id.returncode, 0, pg_id.stderr)
        self.assertEqual(pg_id.stdout.strip(), local_id)
        miss_id = self.run_tool('identity', '--pg', '0' * 16)
        self.assertEqual(miss_id.returncode, 2)
        self.assertIn('release_pg: release_missing:', miss_id.stderr)

        # Rollback before any switch -> no_previous
        rb0 = self.run_tool('rollback')
        self.assertEqual(rb0.returncode, 2)
        self.assertIn('release_pg: no_previous:', rb0.stderr)

        # Switch to missing release -> release_missing
        sw_miss = self.run_tool('switch', '0' * 16)
        self.assertEqual(sw_miss.returncode, 2)
        self.assertIn('release_pg: release_missing:', sw_miss.stderr)

        # Switch to r1 -> (r1, None); rollback still no_previous
        self.assertEqual(self.run_tool('switch', r1.name).returncode, 0)
        self.assertEqual(self.read_state()['current'], [r1.name, None])
        rb1 = self.run_tool('rollback')
        self.assertEqual(rb1.returncode, 2)
        self.assertIn('release_pg: no_previous:', rb1.stderr)

        # Switch to r2 -> (r2, r1); repeated switch to r2 is idempotent
        self.assertEqual(self.run_tool('switch', r2.name).returncode, 0)
        self.assertEqual(self.read_state()['current'], [r2.name, r1.name])
        self.assertEqual(self.run_tool('switch', r2.name).returncode, 0)
        self.assertEqual(self.read_state()['current'], [r2.name, r1.name])

        # Rollback -> (r1, r2), and second rollback -> (r2, r1)
        self.assertEqual(self.run_tool('rollback').returncode, 0)
        self.assertEqual(self.read_state()['current'], [r1.name, r2.name])
        self.assertEqual(self.run_tool('rollback').returncode, 0)
        self.assertEqual(self.read_state()['current'], [r2.name, r1.name])

    def test_zero_vector_release_refused(self):
        rel_dir = fixture(self.tmp_path / 'zero', withdrawn_paths=())
        os.chmod(rel_dir / 'index.sqlite', 0o644)
        os.chmod(rel_dir / 'manifest.json', 0o644)
        with sqlite3.connect(rel_dir / 'index.sqlite') as db:
            db.execute('UPDATE chunks SET embedding = ? WHERE id = 1', (bytes(8 * 2),))
            db.commit()
        rel_mod = _load_mod('rel_rehash_zero', RELEASE_TOOL)
        m = json.loads((rel_dir / 'manifest.json').read_text(encoding='utf-8'))
        m['index']['bytes'] = (rel_dir / 'index.sqlite').stat().st_size
        m['index']['sha256'] = rel_mod.digest(rel_dir / 'index.sqlite')
        new_id = rel_mod.release_id(m)
        m['release_id'] = new_id
        (rel_dir / 'manifest.json').write_bytes(rel_mod.encoded(m))
        renamed = rel_dir.parent / new_id
        rel_dir.rename(renamed)

        r = self.run_tool('import', '--dry-run', renamed, use_fake=False)
        self.assertEqual(r.returncode, 2)
        self.assertIn('release_pg: zero_vectors: 1 empty or all-zero vector', r.stderr)
        self.assertEqual(r.stdout, '')

    def test_standard_library_only(self):
        source = TOOL.read_text(encoding='utf-8')
        tree = ast.parse(source, filename=str(TOOL))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported.add(alias.name.split('.')[0])
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split('.')[0])
        self.assertLessEqual(imported, set(sys.stdlib_module_names))
        self.assertTrue(imported.isdisjoint({'socket', 'urllib', 'http'}))
        self.assertNotIn('shell=True', source)
        self.assertLessEqual(len(source.splitlines()), 600)

    def fresh_state(self, **extra):
        state = {
            'emb_type': '', 'rls_enabled': False, 'releases': {}, 'files': [], 'chunks': [],
            'withdrawn': [], 'current': None, 'calls': [],
            'roles': [], 'databases': ['postgres'], 'grants': [], 'admin': [],
        }
        state.update(extra)
        self.write_state(state)

    def run_scratch_case(self, outcome, release):
        """Run a test with the live tests' setUp and cleanups against the fake psql:
        its body imports release into its first database, then passes, fails or errs."""
        outer = self
        seen = {}
        env = {k: v for k, v in os.environ.items() if k not in ('CORPUS_PG_TEST', 'CORPUS_PSQL', 'FAKE_PG_STATE')}
        env['FAKE_PG_STATE'] = str(self.state_path)

        class Case(_PgScratch, unittest.TestCase):
            def setUp(self):
                self.psql_prefix = [str(outer.fake_psql)]
                self.psql_env = env
                self._scratch_setup()

            def test_body(self):
                seen['dbs'] = (self.db1, self.db2)
                p = outer.run_tool('--db', self.db1, 'import', release)
                seen['import'] = (p.returncode, p.stderr)
                seen['during'] = outer.read_state()
                if outcome == 'failure':
                    self.fail('simulated failure')
                if outcome == 'error':
                    raise RuntimeError('simulated error')

        result = unittest.TestResult()
        Case('test_body').run(result)
        self.assertEqual(result.testsRun, 1)
        self.assertEqual(len(result.failures), 1 if outcome == 'failure' else 0, result.failures)
        self.assertEqual(len(result.errors), 1 if outcome == 'error' else 0, result.errors)
        self.assertEqual(seen['import'][0], 0, seen['import'][1])
        return seen

    def test_role_cleanup_drops_the_databases_then_the_role_the_test_created(self):
        release = fixture(self.tmp_path / 'r1')
        for outcome in ('pass', 'failure', 'error'):
            with self.subTest(outcome=outcome):
                self.fresh_state()
                seen = self.run_scratch_case(outcome, release)
                db1, db2 = seen['dbs']
                self.assertEqual(db1, f'corpus_test_{os.getpid()}')
                self.assertEqual(db2, f'corpus_test_{os.getpid()}_restore')
                self.assertIn(READER_ROLE, seen['during']['roles'])
                self.assertIn(db1, seen['during']['grants'])
                end = self.read_state()
                self.assertEqual(end['admin'], [
                    f'CREATE DATABASE "{db1}";',
                    f'CREATE DATABASE "{db2}";',
                    f'DROP DATABASE IF EXISTS "{db2}";',
                    f'DROP DATABASE IF EXISTS "{db1}";',
                    f'DROP ROLE IF EXISTS {READER_ROLE};',
                ])
                self.assertEqual(end['roles'], [])
                self.assertEqual(end['databases'], ['postgres'])
                self.assertEqual(end['grants'], [])

    def test_role_cleanup_keeps_a_role_and_databases_that_existed_before(self):
        release = fixture(self.tmp_path / 'r1')
        base = f'corpus_test_{os.getpid()}'
        before = ['postgres', 'corpus', base, f'{base}_restore']
        for outcome in ('pass', 'failure', 'error'):
            with self.subTest(outcome=outcome):
                self.fresh_state(roles=[READER_ROLE], databases=list(before), grants=['corpus'])
                seen = self.run_scratch_case(outcome, release)
                db1, db2 = seen['dbs']
                self.assertEqual((db1, db2), (f'{base}_1', f'{base}_1_restore'))
                end = self.read_state()
                self.assertEqual(end['admin'], [
                    f'CREATE DATABASE "{db1}";',
                    f'CREATE DATABASE "{db2}";',
                    f'DROP DATABASE IF EXISTS "{db2}";',
                    f'DROP DATABASE IF EXISTS "{db1}";',
                ])
                self.assertFalse([s for s in end['admin'] if s.startswith('DROP ROLE')])
                self.assertEqual(end['roles'], [READER_ROLE])
                self.assertEqual(end['databases'], before)
                self.assertEqual(end['grants'], ['corpus'])

    def test_role_cleanup_fake_refuses_the_role_while_a_database_holds_its_grants(self):
        self.fresh_state(roles=[READER_ROLE], databases=['postgres', 'scratch'], grants=['scratch'])
        env = {k: v for k, v in os.environ.items() if k not in ('CORPUS_PG_TEST', 'CORPUS_PSQL')}
        env['FAKE_PG_STATE'] = str(self.state_path)
        drop_role = subprocess.run([str(self.fake_psql), '-d', 'postgres'], input=f'DROP ROLE IF EXISTS {READER_ROLE};\n',
                                   capture_output=True, text=True, env=env)
        self.assertNotEqual(drop_role.returncode, 0)
        self.assertIn('cannot be dropped', drop_role.stderr)
        self.assertEqual(self.read_state()['roles'], [READER_ROLE])


@unittest.skipUnless(os.environ.get('CORPUS_PG_TEST'), 'CORPUS_PG_TEST is not set')
class LivePgTest(_PgScratch, unittest.TestCase):
    def setUp(self):
        self.container = os.environ['CORPUS_PG_TEST']
        self.psql_prefix = ['docker', 'exec', '-i', self.container, 'psql']
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self._scratch_setup()

    def _run_tool(self, *args, db=None):
        env = {k: v for k, v in os.environ.items() if k != 'CORPUS_PSQL'}
        return subprocess.run(
            [sys.executable, '-I', '-B', str(TOOL), '--container', self.container, '--db', db or self.db1, *map(str, args)],
            capture_output=True, text=True, env=env,
        )

    def test_live_import_reconcile_switch_rollback_and_dump_restore(self):
        r1 = fixture(Path(self.tmp.name) / 'r1', withdrawn_paths=('docs/c.md',))
        r2 = fixture(Path(self.tmp.name) / 'r2', withdrawn_paths=('docs/b.md',))
        r32 = fixture(Path(self.tmp.name) / 'r32', dtype='float32', dim=8, withdrawn_paths=())

        # Import r1, repeat prints exists, mismatched dtype fails before any row
        p_imp = self._run_tool('import', r1)
        self.assertEqual(p_imp.returncode, 0, p_imp.stderr)
        p_dup = self._run_tool('import', r1)
        self.assertEqual(p_dup.returncode, 0, p_dup.stderr)
        self.assertEqual(p_dup.stdout.strip(), 'exists')
        p_mis = self._run_tool('import', r32)
        self.assertEqual(p_mis.returncode, 2)
        self.assertIn('release_pg: release_invalid:', p_mis.stderr)

        # Identity & reconcile
        local_id = self._run_tool('identity', r1).stdout.strip()
        pg_id = self._run_tool('identity', '--pg', r1.name)
        self.assertEqual(pg_id.returncode, 0, pg_id.stderr)
        self.assertEqual(pg_id.stdout.strip(), local_id)

        p_rec = self._run_tool('reconcile', r1)
        self.assertEqual(p_rec.returncode, 0, p_rec.stdout + p_rec.stderr)
        rec = json.loads(p_rec.stdout)
        self.assertTrue(rec['ok'], rec)
        self.assertTrue(rec['identity']['ok'])
        self.assertTrue(rec['counts']['ok'])
        self.assertTrue(rec['top10']['ok'])
        self.assertTrue(rec['reader']['ok'])
        self.assertIn('documentation', rec['recall_by_class'])
        self.assertIn('blog', rec['recall_by_class'])

        # Verify corpus_reader sees non-withdrawn rows and 0 withdrawn rows
        vis = self._psql_admin(
            "BEGIN; SET LOCAL ROLE corpus_reader; "
            f"SELECT (SELECT count(*) FROM corpus_files WHERE release_id = '{r1.name}'), "
            f"(SELECT count(*) FROM corpus_chunks WHERE release_id = '{r1.name}'); COMMIT;\n",
            db=self.db1,
        ).strip()
        self.assertEqual(vis, '2\t6')

        # Import r2, switch r1 -> r2, rollback -> r1
        self.assertEqual(self._run_tool('import', r2).returncode, 0)
        self.assertEqual(self._run_tool('switch', r1.name).returncode, 0)
        self.assertEqual(self._run_tool('switch', r2.name).returncode, 0)
        cur = self._psql_admin("SELECT release_id, COALESCE(previous, '') FROM corpus_current;\n", db=self.db1).strip()
        self.assertEqual(cur, f'{r2.name}\t{r1.name}')
        self.assertEqual(self._run_tool('rollback').returncode, 0)
        cur_rb = self._psql_admin("SELECT release_id, COALESCE(previous, '') FROM corpus_current;\n", db=self.db1).strip()
        self.assertEqual(cur_rb, f'{r1.name}\t{r2.name}')

        # pg_dump db1 and restore into db2; verify equal identity --pg
        dump = subprocess.run(
            ['docker', 'exec', self.container, 'pg_dump', '-U', 'postgres', '-d', self.db1],
            capture_output=True,
        )
        self.assertEqual(dump.returncode, 0, dump.stderr.decode('utf-8', 'replace'))
        restore = subprocess.run(
            ['docker', 'exec', '-i', self.container, 'psql', '-U', 'postgres', '-d', self.db2,
             '-v', 'ON_ERROR_STOP=1', '-qX'],
            input=dump.stdout, capture_output=True,
        )
        self.assertEqual(restore.returncode, 0, restore.stderr.decode('utf-8', 'replace'))
        pg_id_restored = self._run_tool('identity', '--pg', r1.name, db=self.db2)
        self.assertEqual(pg_id_restored.returncode, 0, pg_id_restored.stderr)
        self.assertEqual(pg_id_restored.stdout.strip(), pg_id.stdout.strip())


if __name__ == '__main__':
    unittest.main()
