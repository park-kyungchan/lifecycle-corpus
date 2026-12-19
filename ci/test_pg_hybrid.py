"""Unit tests for PostgreSQL + pgvector hybrid search (tools/find.py --vector-backend pg,
tools/eval_retrieval.py --mode hybrid-pg, specs/corpus.md R43).

Offline tests run in every ./check using a fake CORPUS_PSQL script and synthetic fixtures with zero
network calls and no real PostgreSQL server. Live container tests run only when CORPUS_PG_TEST
names a running pgvector container.
"""
import ast
import contextlib
import hashlib
import importlib.util
import io
import json
import math
import os
import pathlib
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "ci" / "fixtures"
DOC = "palantir/docs/widgetry/ledger/overview.md"
ANN = "palantir/docs/widgetry/announcements/2026-01.md"
RULES = "palantir/docs/widgetry/ledger/rules.md"
NEWS = "anthropic/writing/news/widget-launch.md"
PLAYBOOK = "docs/rust/00-PLAYBOOK.md"
TALK = "youtube/demo/2026-02-05-abc123.md"
DIM = 768

FAKE_PG_HYBRID_PSQL = r'''
import json
import os
from pathlib import Path
import re
import sys

state_path = Path(os.environ["FAKE_PG_HYBRID_STATE"])
state = json.loads(state_path.read_text(encoding="utf-8"))
sql = sys.stdin.read()
state.setdefault("calls", []).append({"argv": sys.argv[1:], "sql": sql})


def save():
    state_path.write_text(json.dumps(state), encoding="utf-8")


if state.get("fail_rc"):
    save()
    sys.stderr.write(state.get("fail_msg", "ERROR: simulated psql failure\n"))
    sys.exit(int(state["fail_rc"]))


def unquote(s):
    return s.replace("''", "'")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# Validate read-only transaction, corpus_reader RLS, and HNSW ef_search
if "BEGIN READ ONLY;" not in sql:
    save()
    sys.stderr.write("ERROR: expected BEGIN READ ONLY;\n")
    sys.exit(1)
if "SET LOCAL ROLE corpus_reader;" not in sql:
    save()
    sys.stderr.write("ERROR: expected SET LOCAL ROLE corpus_reader;\n")
    sys.exit(1)
if "SET LOCAL hnsw.ef_search =" not in sql:
    save()
    sys.stderr.write("ERROR: expected SET LOCAL hnsw.ef_search\n")
    sys.exit(1)

# Resolve release_id from explicit WHERE r.release_id = '...' or corpus_current
m_rid = re.search(r"WHERE r\.release_id = '((?:[^']|'')*)'", sql)
if m_rid:
    rid = unquote(m_rid.group(1))
elif "(SELECT release_id FROM corpus_current LIMIT 1)" in sql:
    rid = state.get("current")
else:
    save()
    sys.stderr.write("ERROR: cannot determine release_id selection in SQL\n")
    sys.exit(1)

rel = state.get("releases", {}).get(rid) if rid else None
if rel is None:
    save()
    sys.exit(0)

dtype = rel.get("dtype", "float16")
expected_vtype = "vector" if dtype == "float32" else "halfvec"
state["calls"][-1]["resolved_rid"] = rid
state["calls"][-1]["resolved_vtype"] = expected_vtype

# Extract query vector literal
m_vec = re.search(r"CAST\('(\[[^\]]*\])'\s+AS\s+:pg_vtype\((\d+)\)\)", sql)
if not m_vec:
    save()
    sys.stderr.write("ERROR: missing vector CAST in SQL\n")
    sys.exit(1)
q_vec = json.loads(m_vec.group(1))
dim = int(m_vec.group(2))
if len(q_vec) != dim:
    save()
    sys.stderr.write(f"ERROR: vector dim mismatch {len(q_vec)} != {dim}\n")
    sys.exit(1)

# Optional root LIKE filter
m_like = re.search(r"AND path LIKE '((?:[^']|'')*)'", sql)
prefix = unquote(m_like.group(1))[:-1] if m_like and unquote(m_like.group(1)).endswith("%") else None

m_lim = re.search(r"LIMIT\s+(\d+);", sql)
top_k = int(m_lim.group(1)) if m_lim else 120

# Enforce corpus_reader RLS: hide withdrawn paths for this release
withdrawn = set(state.get("withdrawn", {}).get(rid, []))
pool = []
for c in state.get("chunks", []):
    if c["release_id"] != rid:
        continue
    if c["path"] in withdrawn:
        continue
    if prefix is not None and not c["path"].startswith(prefix):
        continue
    sc = dot(c["embedding"], q_vec)
    pool.append((sc, c))

pool.sort(key=lambda item: (-item[0], item[1]["path"].encode("utf-8"), item[1]["start_line"]))
save()
sys.stdout.write(f"__rid__\t{rid}\n")
for sc, c in pool[:top_k]:
    sys.stdout.write(
        f"row\t{c['path']}\t{c['start_line']}\t{c['end_line']}\t{c['source_class']}\t{c['sha256']}\t{sc!r}\n"
    )
sys.exit(0)
'''


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _unit_basis(idx, dim=DIM):
    v = [0.0] * dim
    v[idx] = 1.0
    return v


def _mix(weights, dim=DIM):
    v = [0.0] * dim
    for idx, w in weights.items():
        v[idx] = w
    norm = math.sqrt(sum(x * x for x in v))
    return [x / norm for x in v]


class PgHybridTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.find = _load("pg_hybrid_find", ROOT / "tools" / "find.py")
        cls.ev = _load("pg_hybrid_eval", ROOT / "tools" / "eval_retrieval.py")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.root = self.tmp / "corpus"
        self.root.mkdir()
        for tree in ("palantir", "anthropic"):
            shutil.copytree(FIXTURES / tree / "valid", self.root, dirs_exist_ok=True)
        (self.root / "docs" / "rust").mkdir(parents=True, exist_ok=True)
        (self.root / PLAYBOOK).write_text(
            "---\ntitle: Rust Playbook\ndate: \"2026-02-01\"\n---\n# Rust Playbook\n\n"
            "Zero-cost waiting agents suspend cleanly between tool turns.\n",
            encoding="utf-8",
        )
        (self.root / "youtube" / "demo").mkdir(parents=True, exist_ok=True)
        (self.root / TALK).write_text(
            "---\ntitle: Agent Demo\nchannel: DemoChan\nupload_date: \"2026-02-05\"\n---\n"
            "# Agent Demo\n\n[00:00] Agents can pause and resume without burning compute.\n",
            encoding="utf-8",
        )
        self.releases_dir = self.tmp / "releases"
        self.state_path = self.tmp / "fake_pg_state.json"
        self.fake_psql = self.tmp / "fake_psql.py"
        self.fake_psql.write_text(
            f"#!{sys.executable}\n{FAKE_PG_HYBRID_PSQL}",
            encoding="utf-8",
        )
        self.fake_psql.chmod(self.fake_psql.stat().st_mode | stat.S_IXUSR)

        self.rid_f16 = "da5abe677ea12047"
        self.rid_f32 = "0123456789abcdef"
        self._write_pg_state(current=self.rid_f16)

        env = mock.patch.dict(os.environ, {
            "CORPUS_RELEASES": str(self.releases_dir),
            "CORPUS_PSQL": str(self.fake_psql),
            "FAKE_PG_HYBRID_STATE": str(self.state_path),
        })
        env.start()
        self.addCleanup(env.stop)

    def _sha(self, rel):
        return hashlib.sha256((self.root / rel).read_bytes()).hexdigest()

    def _write_pg_state(self, current=None, withdrawn=None, extra_chunks=None, fail_rc=0, fail_msg=""):
        chunks = [
            {
                "release_id": self.rid_f16,
                "path": DOC,
                "start_line": 1,
                "end_line": 9,
                "source_class": "documentation",
                "sha256": self._sha(DOC),
                "embedding": _unit_basis(0),
            },
            {
                "release_id": self.rid_f16,
                "path": ANN,
                "start_line": 6,
                "end_line": 10,
                "source_class": "announcement",
                "sha256": self._sha(ANN),
                "embedding": _mix({0: 0.7, 1: 0.7}),
            },
            {
                "release_id": self.rid_f16,
                "path": PLAYBOOK,
                "start_line": 5,
                "end_line": 7,
                "source_class": "synthesis",
                "sha256": self._sha(PLAYBOOK),
                "embedding": _unit_basis(2),
            },
            {
                "release_id": self.rid_f16,
                "path": TALK,
                "start_line": 6,
                "end_line": 8,
                "source_class": "transcript",
                "sha256": self._sha(TALK),
                "embedding": _mix({2: 0.8, 3: 0.6}),
            },
            {
                "release_id": self.rid_f32,
                "path": NEWS,
                "start_line": 14,
                "end_line": 16,
                "source_class": "writing",
                "sha256": self._sha(NEWS),
                "embedding": _unit_basis(4),
            },
        ]
        if extra_chunks:
            chunks.extend(extra_chunks)
        state = {
            "current": current,
            "releases": {
                self.rid_f16: {"dtype": "float16", "dim": DIM},
                self.rid_f32: {"dtype": "float32", "dim": DIM},
            },
            "withdrawn": withdrawn or {},
            "chunks": chunks,
            "calls": [],
            "fail_rc": fail_rc,
            "fail_msg": fail_msg,
        }
        self.state_path.write_text(json.dumps(state), encoding="utf-8")

    def _read_pg_state(self):
        return json.loads(self.state_path.read_text(encoding="utf-8"))

    def _write_served_release(self, rid, withdrawn_paths=()):
        rdir = self.releases_dir / rid
        rdir.mkdir(parents=True, exist_ok=True)
        withdrawn = sorted(
            [{"item": f"item:{p}", "path": p, "ruling": "r1", "reason": "withdrawn"} for p in withdrawn_paths],
            key=lambda x: x["path"],
        )
        manifest = {
            "schema": 1,
            "release_id": rid,
            "corpus_commit": "a" * 40,
            "sums_sha256": "b" * 64,
            "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
            "recipe": {"model": "gemini-embedding-001", "dim": DIM, "dtype": "float16",
                       "index_schema": 1, "builder_sha256": "d" * 64},
            "counts": {"files": 0, "chunks": 0, "by_root": {}, "by_class": {}},
            "coverage": {"stale": [], "unindexed": []},
            "eval": None,
            "parent": None,
            "built_at": "2026-04-01T00:00:00Z",
            "withdrawn": withdrawn,
        }
        (rdir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        (self.releases_dir / "current.json").write_text(
            json.dumps({"release_id": rid, "previous": None,
                        "switched_at": "2026-04-01T00:00:00Z", "not_after": None}),
            encoding="utf-8",
        )

    def _run_find(self, argv, embed_fn=None):
        buf_out = io.BytesIO()
        out = io.TextIOWrapper(buf_out, encoding="utf-8")
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.find.main(argv, root=self.root, embed_fn=embed_fn)
        out.flush()
        return code, buf_out.getvalue().decode("utf-8", errors="replace"), err.getvalue()

    def test_pg_hybrid_cli_flag_validation_refuses_misuse(self):
        cases = [
            (["--vector-backend", "pg", "crate"], "requires --hybrid"),
            (["--vector-backend=pg", "--scan", "crate"], "requires --hybrid"),
            (["--hybrid", "--scan", "--vector-backend", "pg", "crate"], "--scan"),
            (["--hybrid", "--vector-backend", "unknown", "crate"], "--vector-backend"),
            (["--hybrid", "--vector-backend", ""], "--vector-backend"),
            (["--hybrid", "--vector-backend", "pg", "--pg-container", "", "crate"], "--pg-container"),
            (["--hybrid", "--vector-backend", "pg", "--pg-db", "", "crate"], "--pg-db"),
        ]
        for argv, needle in cases:
            with self.subTest(argv=argv):
                with mock.patch("subprocess.run", side_effect=AssertionError("subprocess started")):
                    code, out, err = self._run_find(argv)
                self.assertEqual(code, 2, err)
                self.assertEqual(out, "")
                self.assertIn(needle, err)

    def test_pg_hybrid_offline_default_opens_no_socket_and_starts_no_process(self):
        with mock.patch("socket.socket", side_effect=AssertionError("socket opened")), \
                mock.patch("socket.create_connection", side_effect=AssertionError("connection opened")), \
                mock.patch("subprocess.Popen", side_effect=AssertionError("Popen started")), \
                mock.patch("subprocess.run", side_effect=AssertionError("run started")):
            code, out, err = self._run_find(["crate", "key"])
        self.assertEqual(code, 0, err)
        self.assertIn(DOC, out)
        self.assertEqual(self._read_pg_state()["calls"], [])

    def test_pg_hybrid_backend_search_rls_release_selection_dtype_and_root_filter(self):
        # Registered in VECTOR_BACKENDS["pg"]
        backend = self.find.get_vector_backend("pg")
        self.assertIsInstance(backend, self.find.VectorBackend)
        self.assertIsInstance(backend, self.find.PgVectorBackend)
        self.assertEqual(backend.name, "pg")

        # 1. Default corpus_current selection (float16 -> halfvec) with root="all"
        res = backend.search(_unit_basis(0), "all", top_k=10)
        self.assertEqual(len(res), 4)
        self.assertEqual(res[0][1]["path"], DOC)
        self.assertAlmostEqual(res[0][0], 1.0, places=5)
        self.assertEqual(res[0][1], {
            "id": None,
            "path": DOC,
            "root": "palantir",
            "start_line": 1,
            "end_line": 9,
            "heading": "",
            "source_class": "documentation",
            "doc_date": "",
            "preview": "",
            "sha256": self._sha(DOC),
        })
        self.assertEqual(backend.last_stats["backend"], "pg")
        self.assertEqual(backend.last_stats["chunks"], 4)
        self.assertEqual(backend.last_stats["release_id"], self.rid_f16)
        self.assertIsInstance(backend.last_stats["scan_ms"], float)
        self.assertNotIn("scale_warning", backend.last_stats)

        call0 = self._read_pg_state()["calls"][-1]
        self.assertIn("BEGIN READ ONLY;", call0["sql"])
        self.assertIn("SET LOCAL ROLE corpus_reader;", call0["sql"])
        self.assertIn("SET LOCAL hnsw.ef_search = 100;", call0["sql"])
        self.assertIn("(SELECT release_id FROM corpus_current LIMIT 1)", call0["sql"])
        self.assertEqual(call0["resolved_vtype"], "halfvec")
        self.assertIn("-v", call0["argv"])
        self.assertIn("ON_ERROR_STOP=1", call0["argv"])
        self.assertIn("-AtqX", call0["argv"])

        # 2. Root filtering: palantir only
        res_pal = backend.search(_unit_basis(0), "palantir", top_k=10)
        self.assertEqual([r[1]["path"] for r in res_pal], [DOC, ANN])
        self.assertIn("AND path LIKE 'palantir/%'", self._read_pg_state()["calls"][-1]["sql"])

        # 3. Explicit release_id selecting float32 release -> vector(dim)
        backend_f32 = self.find.get_vector_backend("pg", release_id=self.rid_f32)
        res_f32 = backend_f32.search(_unit_basis(4), "all", top_k=5)
        self.assertEqual(len(res_f32), 1)
        self.assertEqual(res_f32[0][1]["path"], NEWS)
        self.assertEqual(backend_f32.last_stats["release_id"], self.rid_f32)
        self.assertEqual(self._read_pg_state()["calls"][-1]["resolved_vtype"], "vector")

        # 4. RLS hides withdrawn chunks for corpus_reader
        self._write_pg_state(current=self.rid_f16, withdrawn={self.rid_f16: [DOC]})
        res_rls = backend.search(_unit_basis(0), "palantir", top_k=10)
        self.assertEqual([r[1]["path"] for r in res_rls], [ANN])

    def test_pg_hybrid_docker_exec_transport_and_psql_failure_no_fallback(self):
        # Without CORPUS_PSQL, builds docker exec -u postgres -i <container> psql -U postgres -d <db> ...
        with mock.patch.dict(os.environ, {"CORPUS_PSQL": ""}):
            backend = self.find.PgVectorBackend(pg_container="my-pg", pg_db="my_corpus")
            fake_proc = subprocess.CompletedProcess(
                args=[], returncode=0,
                stdout=f"__rid__\t{self.rid_f16}\nrow\t{DOC}\t1\t9\tdocumentation\t{self._sha(DOC)}\t0.95\n",
                stderr="",
            )
            with mock.patch("subprocess.run", return_value=fake_proc) as m_run:
                res = backend.search(_unit_basis(0), "all", top_k=5)
            cmd = m_run.call_args[0][0]
            self.assertEqual(
                cmd[:11],
                ["docker", "exec", "-u", "postgres", "-i", "my-pg", "psql", "-U", "postgres", "-d", "my_corpus"],
            )
            self.assertIn("ON_ERROR_STOP=1", cmd)
            self.assertIn("-AtqX", cmd)
            self.assertEqual(len(res), 1)

        # psql non-zero exit causes exit 2 and never falls back to SQLite
        self._write_pg_state(current=self.rid_f16, fail_rc=2, fail_msg="FATAL: connection refused\n")
        with mock.patch.object(self.find.SqliteNumpyBackend, "search",
                               side_effect=AssertionError("fell back to sqlite")):
            code, out, err = self._run_find(
                ["--hybrid", "--vector-backend", "pg", "crate"],
                embed_fn=lambda _q: _unit_basis(0),
            )
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("connection refused", err)

    def test_pg_hybrid_find_rrf_fusion_stale_and_withdrawn_drops(self):
        # RRF fusion + START.md conflict/alias/checklist invariants via --hybrid --vector-backend pg
        code, out, err = self._run_find(
            ["--hybrid", "--vector-backend", "pg", "--root", "palantir", "crate", "key"],
            embed_fn=lambda _q: _mix({0: 0.7, 1: 0.7}),
        )
        self.assertEqual(code, 0, err)
        self.assertIn("hybrid hits", out)
        self.assertIn("lex=#", out)
        self.assertIn("sem=#", out)
        self.assertIn("cos=", out)
        self.assertIn("conflict language-data.crate-key-name:", out)
        self.assertIn("answer checklist: the answer form of palantir/START.md", out)

        # Served release passes release_id into PgVectorBackend; stale & withdrawn rows dropped
        self._write_served_release(self.rid_f16, withdrawn_paths=[ANN])
        self._write_pg_state(
            current=self.rid_f16,
            extra_chunks=[{
                "release_id": self.rid_f16,
                "path": RULES,
                "start_line": 1,
                "end_line": 5,
                "source_class": "documentation",
                "sha256": "0" * 64,  # stale sha256
                "embedding": _unit_basis(0),
            }],
        )
        code, out, err = self._run_find(
            ["--hybrid", "--vector-backend", "pg", "--root", "palantir", "한글질의"],
            embed_fn=lambda _q: _unit_basis(0),
        )
        self.assertEqual(code, 0, err)
        self.assertIn(f"release: {self.rid_f16}", out)
        self.assertIn("1 stale rows dropped", out)
        self.assertIn("1 withdrawn hits dropped", out)
        self.assertIn("1 hybrid hits (0 lexical, 1 semantic)", out)
        self.assertIn(DOC + ":1-9", out)
        self.assertNotIn(ANN + ":6-10 ·", out)
        self.assertNotIn(RULES, out)
        last_call = self._read_pg_state()["calls"][-1]
        self.assertIn(f"WHERE r.release_id = '{self.rid_f16}'", last_call["sql"])

    def test_pg_hybrid_eval_retrieval_mode_hybrid_pg(self):
        gold = self.tmp / "gold.jsonl"
        rows = [
            {"id": "g-doc", "question": "stamp written at the gate by whom",
             "deciding": [{"path": DOC, "lines": [9, 9]}], "class": "documentation", "from": "test"},
            {"id": "g-talk", "question": "agents pausing and resuming without burning compute",
             "deciding": [{"path": TALK, "lines": [8, 8]}], "class": "transcript", "from": "test"},
        ]
        gold.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")

        # 1. Refused exit 3 without credentials
        home = self.tmp / "empty-home"
        home.mkdir()
        out_s, err_s = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"HOME": str(home), "GOOGLE_APPLICATION_CREDENTIALS": ""}), \
                mock.patch.object(self.ev, "ADC_ROOT", self.tmp / "none.json"), \
                contextlib.redirect_stdout(out_s), contextlib.redirect_stderr(err_s):
            code = self.ev.main(["--gold", str(gold), "--mode", "hybrid-pg"], root=self.root)
        self.assertEqual(code, 3)
        self.assertIn("no_credential", err_s.getvalue())

        # 2. Runs end-to-end against fake CORPUS_PSQL and reports mode + pg:<db>
        out_s, err_s = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out_s), contextlib.redirect_stderr(err_s):
            code = self.ev.main(
                ["--gold", str(gold), "--mode", "hybrid-pg", "--pg-db", "corpus_eval", "--max", "5"],
                root=self.root,
                embed_fn=lambda _q: _mix({0: 0.8, 2: 0.6}),
            )
        self.assertEqual(code, 0, err_s.getvalue())
        report = json.loads(out_s.getvalue())
        self.assertEqual(report["mode"], "hybrid-pg")
        self.assertEqual(report["vector_db"], "pg:corpus_eval")
        self.assertEqual(report["n"], 2)
        self.assertEqual(report["searched"], 2)
        self.assertEqual(report["hit_at"], {"3": 1.0, "5": 1.0, "10": 1.0})
        self.assertEqual(report["by_class"]["transcript"]["hit_at"]["10"], 1.0)
        self.assertIsInstance(report["median_seconds"], float)

    def test_pg_hybrid_stdlib_only_no_third_party_pg_driver(self):
        forbidden = {"psycopg", "psycopg2", "asyncpg", "pg8000", "sqlalchemy"}
        for rel in ("tools/find.py", "tools/eval_retrieval.py"):
            tree = ast.parse((ROOT / rel).read_text(encoding="utf-8"), filename=rel)
            imported = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imported.update(a.name.split(".")[0] for a in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imported.add(node.module.split(".")[0])
            self.assertFalse(imported & forbidden, f"{rel} imported {imported & forbidden}")


@unittest.skipUnless(os.environ.get("CORPUS_PG_TEST"), "set CORPUS_PG_TEST=<container> for live pgvector tests")
class PgHybridLiveTest(unittest.TestCase):
    def test_pg_hybrid_live_container_query_and_rls(self):
        container = os.environ["CORPUS_PG_TEST"]
        find = _load("pg_hybrid_live_find", ROOT / "tools" / "find.py")
        rel_pg = _load("pg_hybrid_live_rel_pg", ROOT / "tools" / "release_pg.py")
        build = _load("pg_hybrid_live_build", ROOT / "tools" / "build_embeddings.py")
        db_name = f"corpus_pg_hybrid_test_{os.getpid()}"

        def admin_psql(sql):
            proc = subprocess.run(
                ["docker", "exec", "-u", "postgres", "-i", container, "psql", "-U", "postgres", "-d", "postgres",
                 "-v", "ON_ERROR_STOP=1", "-AtqX"],
                input=sql, capture_output=True, text=True, check=True,
            )
            return proc.stdout

        admin_psql(f'CREATE DATABASE "{db_name}";\n')
        try:
            with tempfile.TemporaryDirectory() as td:
                tmp = pathlib.Path(td)
                corpus = tmp / "corpus"
                shutil.copytree(FIXTURES / "palantir" / "valid", corpus)
                db_path = tmp / "index.sqlite"
                conn = build.init_db(db_path, model="gemini-embedding-001", dim=4, dtype="float16")
                doc_sha = hashlib.sha256((corpus / DOC).read_bytes()).hexdigest()
                ann_sha = hashlib.sha256((corpus / ANN).read_bytes()).hexdigest()
                conn.executemany(
                    "INSERT INTO files(path, root, sha256, line_count, chunk_count, indexed_at) VALUES (?,?,?,?,?,?)",
                    [(DOC, "palantir", doc_sha, 9, 1, "2026-04-01T00:00:00Z"),
                     (ANN, "palantir", ann_sha, 24, 1, "2026-04-01T00:00:00Z")],
                )
                conn.executemany(
                    "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date,"
                    " sha256, preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    [
                        (DOC, "palantir", 1, 9, "Ledger overview", "documentation", "2026-01-15",
                         doc_sha, "crate key", build.pack_vector([1.0, 0.0, 0.0, 0.0], dim=4, dtype="float16")),
                        (ANN, "palantir", 6, 10, "Announcements", "announcement", "2026-01-25",
                         ann_sha, "renamed", build.pack_vector([0.7, 0.7, 0.0, 0.0], dim=4, dtype="float16")),
                    ],
                )
                conn.commit()
                conn.close()

                rid = "1111222233334444"
                manifest = {
                    "schema": 1, "release_id": rid, "corpus_commit": "a" * 40,
                    "sums_sha256": "b" * 64,
                    "index": {"file": "index.sqlite", "bytes": db_path.stat().st_size,
                              "sha256": hashlib.sha256(db_path.read_bytes()).hexdigest()},
                    "recipe": {"model": "gemini-embedding-001", "dim": 4, "dtype": "float16",
                               "index_schema": 1, "builder_sha256": "d" * 64},
                    "counts": {"files": 2, "chunks": 2, "by_root": {"palantir": 2}, "by_class": {}},
                    "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
                    "built_at": "2026-04-01T00:00:00Z",
                    "withdrawn": [{"item": "i1", "path": ANN, "ruling": "r1", "reason": "test"}],
                }
                cmd = ["docker", "exec", "-u", "postgres", "-i", container, "psql", "-U", "postgres", "-d", db_name,
                       "-v", "ON_ERROR_STOP=1", "-AtqX", "-F", "\t"]
                rel_pg.run_psql(cmd, lambda fh: rel_pg.write_import_sql(fh, manifest, db_path))
                rel_pg.pg_write_current(cmd, rid, None)

                with mock.patch.dict(os.environ, {"CORPUS_PSQL": ""}):
                    backend = find.PgVectorBackend(pg_container=container, pg_db=db_name)
                    res = backend.search([1.0, 0.0, 0.0, 0.0], "palantir", top_k=5)
                # ANN is withdrawn and must be hidden by corpus_reader RLS
                self.assertEqual([r[1]["path"] for r in res], [DOC])
                self.assertEqual(backend.last_stats["release_id"], rid)
        finally:
            admin_psql(f'DROP DATABASE IF EXISTS "{db_name}";\n')


if __name__ == "__main__":
    unittest.main()
