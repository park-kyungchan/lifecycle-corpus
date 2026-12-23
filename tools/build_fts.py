"""Write one SQLite FTS5 table over every chunk's lines, context and questions into a build copy (R40).

  python3 -I -B tools/build_fts.py --index PATH --model M [--corpus-root DIR]

The index is a build copy of the index of tools/build_embeddings.py (made with --from, or an SQLite
backup) that may hold the table chunk_context of tools/chunk_context.py. The corpus root (default:
the repository holding this file) is where a chunk's path is read.

It writes the FTS5 table chunk_fts (tokenizer unicode61 remove_diacritics 2), columns path,
start_line, end_line, sha256, source_class, doc_date (these six UNINDEXED), heading, body, context
and questions, with one row per row of chunks whose file's working bytes still have the chunk's
SHA-256 (the files tools/chunk_context.py reads: under palantir/, anthropic/, docs/, theory/ or youtube/,
outside raw, index, maps, text and sources). body is the chunk's lines from the working copy,
front matter excluded as chunk_file of tools/build_embeddings.py excludes it; context and
questions are the two columns of the chunk's chunk_context row of model M and the prompt version
PROMPT_VERSION of tools/chunk_context.py, questions joined by newlines, both empty when the chunk
has no such row. An earlier chunk_fts is replaced in the same transaction, which also writes the
meta rows fts_model, fts_prompt_version, fts_rows and fts_context_rows. The tables chunks, files
and chunk_context are never changed.

Refused with exit 2 as tools/chunk_context.py ingest refuses: `sealed_index` when the index's
directory (as given or resolved) holds manifest.json, `source_index` when the index resolves to
build_embeddings.py's DEFAULT_DB. Prints `fts: <rows> rows, <context_rows> with context, <skipped>
stale chunks skipped`; refusals print `build_fts: <code>: <detail>` on standard error.
Python 3, standard library only; opens no socket and starts no process.
"""
import importlib.util
import json
import pathlib
import sqlite3
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
TABLE = "chunk_fts"
TOKENIZE = "unicode61 remove_diacritics 2"
UNINDEXED = ("path", "start_line", "end_line", "sha256", "source_class", "doc_date")
INDEXED = ("heading", "body", "context", "questions")
CREATE = "CREATE VIRTUAL TABLE {} USING fts5({}, tokenize='{}')".format(
    TABLE, ", ".join([f"{c} UNINDEXED" for c in UNINDEXED] + list(INDEXED)), TOKENIZE)
META = ("fts_model", "fts_prompt_version", "fts_rows", "fts_context_rows")
USAGE = "usage: python3 -I -B tools/build_fts.py --index PATH --model M [--corpus-root DIR]\n"
OPTIONS = {"--index": True, "--model": True, "--corpus-root": False}
_MODULES = {}


def context_tool():
    """tools/chunk_context.py, loaded once by path (its import starts nothing)."""
    if "chunk_context" not in _MODULES:
        spec = importlib.util.spec_from_file_location("build_fts_chunk_context", TOOLS / "chunk_context.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _MODULES["chunk_context"] = module
    return _MODULES["chunk_context"]


def parse(argv):
    Refusal = context_tool().Refusal
    opts, i = {}, 0
    while i < len(argv):
        name = argv[i]
        if name not in OPTIONS or name in opts:
            raise Refusal("usage", f"unknown or repeated argument {name}")
        if i + 1 >= len(argv):
            raise Refusal("usage", f"{name} needs a value")
        opts[name] = argv[i + 1]
        i += 2
    for name, required in OPTIONS.items():
        if required and name not in opts:
            raise Refusal("usage", f"build_fts needs {name}")
    if not opts["--model"] or any(not m.strip() for m in opts["--model"].split(",")):
        raise Refusal("usage", "--model is not empty")
    return opts


def contexts(conn, names, model, version):
    """{(path, start_line, end_line, sha256): (context, questions joined by newlines)}.

    Accepts a single model name or a priority-ordered comma-separated list (e.g.
    'gemini-helium,gemini-3-flash-preview'); the first listed model wins per chunk.
    """
    if "chunk_context" not in names:
        return {}
    models = [m.strip() for m in model.split(",") if m.strip()]
    out = {}
    for m in models:
        for path, a, b, sha, ctx, qs in conn.execute(
                "SELECT path, start_line, end_line, sha256, context, questions FROM chunk_context"
                " WHERE model=? AND prompt_version=?", (m, version)):
            key = (path, a, b, sha)
            if key in out:
                continue
            try:
                questions = json.loads(qs)
            except (TypeError, ValueError):
                questions = []
            if not isinstance(questions, list):
                questions = []
            out[key] = (ctx or "", "\n".join(q for q in questions if isinstance(q, str)))
    return out


def body(wc, c):
    """The chunk's lines of the working copy, without the front matter, as chunk_file reads them."""
    lines = wc.file(c["path"])["lines"]
    _, start = context_tool().builder().front_matter(lines)
    first = max(c["start_line"] - 1, start)
    return "\n".join(lines[first:c["end_line"]]).strip()


def rows_of(chunks, ctx, wc):
    """(rows to write, rows with context, stale chunks skipped)."""
    rows, with_context, skipped = [], 0, 0
    for c in chunks:
        if wc.state(c) not in ("ok", "captions"):
            skipped += 1
            continue
        context, questions = ctx.get((c["path"], c["start_line"], c["end_line"], c["sha256"]), ("", ""))
        if context:
            with_context += 1
        rows.append((c["path"], c["start_line"], c["end_line"], c["sha256"], c["source_class"], c["doc_date"],
                     c["heading"], body(wc, c), context, questions))
    return rows, with_context, skipped


def write(conn, rows, model, version, with_context):
    conn.isolation_level = None
    conn.execute("BEGIN IMMEDIATE")
    try:
        conn.execute(f"DROP TABLE IF EXISTS {TABLE}")
        conn.execute(CREATE)
        conn.executemany(f"INSERT INTO {TABLE}({', '.join(UNINDEXED + INDEXED)}) VALUES (?,?,?,?,?,?,?,?,?,?)",
                         rows)
        conn.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
        conn.executemany("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)",
                         list(zip(META, (model, version, str(len(rows)), str(with_context)))))
        conn.execute("COMMIT")
    except BaseException:
        conn.execute("ROLLBACK")
        raise


def run(opts, out):
    cc = context_tool()
    index = opts["--index"]
    if cc.sealed_dir(index):
        raise cc.Refusal("sealed_index", f"{index}: its directory holds manifest.json (a sealed release, R31)")
    if cc.is_source_index(index):
        raise cc.Refusal("source_index", f"{index} is the source index; write into a copy made by"
                                         " tools/build_embeddings.py --from (R31)")
    model, version = opts["--model"], cc.PROMPT_VERSION
    wc = cc.WorkingCopy(opts.get("--corpus-root") or ROOT)
    conn, names = cc.open_index(index, write=True)
    try:
        chunks = cc.index_chunks(conn)
        rows, with_context, skipped = rows_of(chunks, contexts(conn, names, model, version), wc)
        write(conn, rows, model, version, with_context)
    except sqlite3.Error as e:
        raise cc.Refusal("index_write", f"{index}: {e}")
    finally:
        conn.close()
    out.write(f"fts: {len(rows)} rows, {with_context} with context, {skipped} stale chunks skipped\n")
    return 0


def main(argv=None, out=None, err=None):
    argv = sys.argv[1:] if argv is None else argv
    out = out or sys.stdout
    err = err or sys.stderr
    cc = context_tool()
    try:
        return run(parse(argv), out)
    except cc.Refusal as e:
        err.write(f"build_fts: {e}\n")
        if e.code == "usage":
            err.write(USAGE)
        return 2


if __name__ == "__main__":
    sys.exit(main())
