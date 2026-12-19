"""Generate Vertex AI gemini-embedding-001 batch JSONL requests for contextualized chunks and ingest embeddings (R44).

  python3 -I -B tools/context_embed.py requests --index PATH --out FILE --context-model M
                                       [--embed-model E] [--dim N] [--only-missing]
                                       [--include-without-context] [--limit N] [--offset N]
                                       [--corpus-root DIR]
  python3 -I -B tools/context_embed.py ingest --index PATH --predictions FILE --embed-model E
                                       --context-model M

The index is a build copy of the index of tools/build_embeddings.py (made with --from or an SQLite
backup) holding tables meta, files and chunks, and optionally chunk_context (R39) and chunk_fts
(R40). The corpus root (default: the repository holding this file) is where a chunk's path is read.

requests  writes one JSON line per selected chunk in deterministic index order (path bytes,
          start_line, end_line): a Vertex AI Gemini Embedding 001 batch request
          {"key": "<path>:<a>-<b>@<sha12>",
           "request": {"content": {"parts": [{"text": <embed_text>}]},
                       "embed_content_config": {"output_dimensionality": <dim>,
                                                "task_type": "RETRIEVAL_DOCUMENT"}}}
          with no fileData or inlineData, and U+0085, U+2028 and U+2029 escaped so every JSONL
          record is one line. Skips stale chunks whose working file SHA-256 differs or whose path
          lies outside R39 roots/skip-parts. By default emits only chunks with a matching
          chunk_context row for (model=M, prompt_version=chunk_context.PROMPT_VERSION);
          --include-without-context also emits non-stale chunks without context. --only-missing
          skips chunks already recorded in context_embed_done for (embed_model, context_model,
          prompt_version) at the chunk's sha256 before --offset/--limit.
          Prints `requests: <n> chunks, <bytes> bytes, <with_context> with context, <skipped_stale> stale skipped`.

ingest    reads Vertex AI embedding batch output JSONL (primary response.embedding.values with
          response.tokenCount, fallback response.predictions[0].embeddings.values with
          statistics.token_count), counts input tokens on every line reporting tokens (rejected
          lines too), rejects invalid/error/unmatched/wrong-dim/non-finite/zero-norm lines,
          L2-normalizes and packs vectors matching meta.dtype, updates chunks.embedding and
          records context_embed_done idempotently in one BEGIN IMMEDIATE transaction, and sets
          meta keys normalized='1', context_embed_model, context_embed_context_model,
          context_embed_prompt_version, context_embed_rows, and (when ingested > 0) updated_at.
          Refused with exit 2: sealed_index, source_index, index_unreadable, model_mismatch.
          Never alters files, chunk_context, chunk_fts or other chunks columns.
          Prints `ingested: <n>, rejected: <r>, tokens in <i>`.

Refusals print `context_embed: <code>: <detail>` on standard error and exit 2. Python 3, standard
library only; opens no socket and starts no process; never writes in a directory holding
manifest.json or DEFAULT_DB.
"""
import datetime
import hashlib
import importlib.util
import json
import math
import os
import pathlib
import re
import sqlite3
import struct
import sys
import tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
TABLE = """
CREATE TABLE IF NOT EXISTS context_embed_done (
    path TEXT NOT NULL,
    start_line INTEGER NOT NULL,
    end_line INTEGER NOT NULL,
    sha256 TEXT NOT NULL,
    embed_model TEXT NOT NULL,
    context_model TEXT NOT NULL,
    prompt_version TEXT NOT NULL,
    input_tokens INTEGER,
    PRIMARY KEY (path, start_line, end_line, sha256, embed_model, context_model, prompt_version)
)
"""
USAGE = (
    "usage: python3 -I -B tools/context_embed.py requests --index PATH --out FILE --context-model M\n"
    "                                         [--embed-model E] [--dim N] [--only-missing]\n"
    "                                         [--include-without-context] [--limit N] [--offset N]\n"
    "                                         [--corpus-root DIR]\n"
    "       python3 -I -B tools/context_embed.py ingest --index PATH --predictions FILE"
    " --embed-model E --context-model M\n"
)
OPTIONS = {
    "requests": {
        "--index": True,
        "--out": True,
        "--context-model": True,
        "--embed-model": False,
        "--dim": False,
        "--only-missing": None,
        "--include-without-context": None,
        "--limit": False,
        "--offset": False,
        "--corpus-root": False,
    },
    "ingest": {
        "--index": True,
        "--predictions": True,
        "--embed-model": True,
        "--context-model": True,
    },
}
_MODULES = {}


def _load(name):
    """Load a sibling tool once by path (its import starts nothing)."""
    if name not in _MODULES:
        spec = importlib.util.spec_from_file_location(f"context_embed_{name}", TOOLS / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _MODULES[name] = module
    return _MODULES[name]


def context_tool():
    return _load("chunk_context")


def fts_tool():
    return _load("build_fts")


def builder():
    return context_tool().builder()


# ---------------------------------------------------------------- arguments

def parse(argv):
    Refusal = context_tool().Refusal
    if not argv or argv[0] not in OPTIONS:
        raise Refusal("usage", "a command is one of requests, ingest")
    command, spec, opts = argv[0], OPTIONS[argv[0]], {}
    rest = argv[1:]
    i = 0
    while i < len(rest):
        name = rest[i]
        if name not in spec or name in opts:
            raise Refusal("usage", f"unknown or repeated argument {name}")
        if spec[name] is None:
            opts[name] = True
            i += 1
            continue
        if i + 1 >= len(rest):
            raise Refusal("usage", f"{name} needs a value")
        opts[name] = rest[i + 1]
        i += 2
    for name, required in spec.items():
        if required and name not in opts:
            raise Refusal("usage", f"{command} needs {name}")
    for name in ("--context-model", "--embed-model"):
        if name in opts and not opts[name]:
            raise Refusal("usage", f"{name} must not be empty")
    for name in ("--limit", "--offset"):
        if name in opts and not re.fullmatch(r"[0-9]+", opts[name]):
            raise Refusal("usage", f"{name} is a whole number")
    if "--dim" in opts and not (re.fullmatch(r"[0-9]+", opts["--dim"]) and int(opts["--dim"]) > 0):
        raise Refusal("usage", "--dim is a positive integer")
    return command, opts


# ---------------------------------------------------------------- index

def open_index(path, write=False):
    cc = context_tool()
    p = pathlib.Path(path)
    if not p.is_file():
        raise cc.Refusal("index_unreadable", f"{path} is not a file")
    uri = p.resolve().as_uri() + ("?mode=rw" if write else "?mode=ro")
    if not write and cc.sealed_dir(p):
        uri += "&immutable=1"
    try:
        conn = sqlite3.connect(uri, uri=True)
        names = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    except sqlite3.Error as e:
        raise cc.Refusal("index_unreadable", f"{path}: {e}")
    if "chunks" not in names:
        conn.close()
        raise cc.Refusal("index_unreadable", f"{path} holds no table chunks")
    return conn, names


def read_meta(conn, names, path, require_all=True):
    cc = context_tool()
    b = builder()
    if "meta" not in names:
        raise cc.Refusal("index_unreadable", f"{path} holds no table meta")
    try:
        meta = dict(conn.execute("SELECT key, value FROM meta"))
    except sqlite3.Error as e:
        raise cc.Refusal("index_unreadable", f"{path}: {e}")
    dim_raw = meta.get("dim")
    if not isinstance(dim_raw, str) or not re.fullmatch(r"[0-9]+", dim_raw) or int(dim_raw) <= 0:
        raise cc.Refusal("index_unreadable", f"{path}: missing or invalid meta.dim")
    dim = int(dim_raw)
    if not require_all:
        return meta, dim
    model = meta.get("model")
    if not isinstance(model, str) or not model:
        raise cc.Refusal("index_unreadable", f"{path}: missing or invalid meta.model")
    dtype = meta.get("dtype")
    if dtype not in b.DTYPE_STRUCT_FMT:
        raise cc.Refusal("index_unreadable", f"{path}: missing or invalid meta.dtype")
    return meta, model, dim, dtype


def done_keys(conn, names, embed_model, context_model, prompt_version):
    if "context_embed_done" not in names:
        return set()
    return {
        tuple(r)
        for r in conn.execute(
            "SELECT path, start_line, end_line, sha256 FROM context_embed_done"
            " WHERE embed_model=? AND context_model=? AND prompt_version=?",
            (embed_model, context_model, prompt_version),
        )
    }


# ---------------------------------------------------------------- requests

def embed_text(c, wc, ctx_row):
    b = builder()
    fts = fts_tool()
    title = wc.file(c["path"])["title"]
    prefix = f"[{c['root']} | {c['source_class']} | {title} | {c['heading']} | {c['doc_date']}]"
    chunk_body = fts.body(wc, c)
    if len(chunk_body) > b.HARD_MAX_EMBED_CHARS:
        chunk_body = chunk_body[:b.HARD_MAX_EMBED_CHARS]
    if ctx_row is not None:
        context, questions = ctx_row
        if context and questions:
            return f"{prefix}\n{context}\n{questions}\n\n{chunk_body}"
        if context:
            return f"{prefix}\n{context}\n\n{chunk_body}"
        if questions:
            return f"{prefix}\n{questions}\n\n{chunk_body}"
    return f"{prefix}\n{chunk_body}"


def embed_cache_key(c, wc, ctx_row, embed_model="gemini-embedding-001", dim=768,
                    norm_recipe="l2_f16", context_model="gemini-3-flash-preview",
                    prompt_version=None):
    """Full-input embedding cache key incorporating context_cache_key and generated questions (MF-06)."""
    cc = context_tool()
    pv = prompt_version or cc.PROMPT_VERSION
    ctx_key = cc.context_cache_key(c, wc, model=context_model, prompt_version=pv)
    full_input = embed_text(c, wc, ctx_row)
    payload = {
        "context_cache_key": ctx_key,
        "full_embedding_input": full_input,
        "embed_model": embed_model,
        "embed_dim": int(dim),
        "norm_recipe": norm_recipe,
    }
    canon = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canon).hexdigest()


def request_line(c, wc, ctx_row, dim):
    cc = context_tool()
    text = embed_text(c, wc, ctx_row)
    body = {
        "key": cc.key_of(c),
        "request": {
            "content": {"parts": [{"text": text}]},
            "embed_content_config": {
                "output_dimensionality": dim,
                "task_type": "RETRIEVAL_DOCUMENT",
            },
        },
    }
    line = json.dumps(body, ensure_ascii=False, separators=(",", ":"))
    for ch in cc.LINE_BREAKS:
        line = line.replace(ch, "\\u%04x" % ord(ch))
    return line + "\n"


def _same_path(a, b):
    pa, pb = pathlib.Path(a), pathlib.Path(b)
    if pa.resolve() == pb.resolve():
        return True
    try:
        return pa.exists() and pb.exists() and os.path.samefile(pa, pb)
    except OSError:
        return False


def write_out(out, lines, index=None):
    cc = context_tool()
    out = pathlib.Path(out)
    if cc.sealed_dir(out):
        raise cc.Refusal("sealed_dir", f"{out.parent} holds manifest.json")
    if cc.is_source_index(out):
        raise cc.Refusal("source_index", f"{out} is the source index; refusing to overwrite DEFAULT_DB")
    if index is not None and _same_path(out, index):
        raise cc.Refusal("out_is_index", f"{out} is the same file as --index")
    if not out.parent.is_dir():
        raise cc.Refusal("usage", f"{out.parent} is not a directory")
    data = "".join(lines).encode("utf-8")
    fd, tmp = tempfile.mkstemp(prefix=".context-embed-", dir=str(out.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, out)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return len(data)


def cmd_requests(opts, out, err):
    cc = context_tool()
    fts = fts_tool()
    b = builder()
    index_path = opts["--index"]
    context_model = opts["--context-model"]
    embed_model = opts.get("--embed-model", b.DEFAULT_MODEL)
    prompt_version = cc.PROMPT_VERSION
    only_missing = "--only-missing" in opts
    include_without = "--include-without-context" in opts
    offset = int(opts.get("--offset", "0"))
    limit = int(opts["--limit"]) if "--limit" in opts else None

    conn, names = open_index(index_path, write=False)
    try:
        if "--dim" in opts:
            dim = int(opts["--dim"])
        else:
            _, dim = read_meta(conn, names, index_path, require_all=False)
        chunks = cc.index_chunks(conn)
        ctx = fts.contexts(conn, names, context_model, prompt_version)
        done = done_keys(conn, names, embed_model, context_model, prompt_version) if only_missing else set()
    finally:
        conn.close()

    wc = cc.WorkingCopy(opts.get("--corpus-root") or ROOT)
    eligible = []
    skipped_stale = 0
    for c in chunks:
        if wc.state(c) not in ("ok", "captions"):
            skipped_stale += 1
            continue
        k = (c["path"], c["start_line"], c["end_line"], c["sha256"])
        ctx_row = ctx.get(k)
        if ctx_row is None and not include_without:
            continue
        if only_missing and k in done:
            continue
        eligible.append((c, ctx_row))

    if offset:
        eligible = eligible[offset:]
    if limit is not None:
        eligible = eligible[:limit]

    with_context = sum(1 for _, ctx_row in eligible if ctx_row is not None)
    lines = [request_line(c, wc, ctx_row, dim) for c, ctx_row in eligible]
    size = write_out(opts["--out"], lines, index=index_path)
    out.write(
        f"requests: {len(eligible)} chunks, {size} bytes, {with_context} with context,"
        f" {skipped_stale} stale skipped\n"
    )
    return 0


# ---------------------------------------------------------------- ingest

def _parse_nonneg_int(v):
    if type(v) is int and v >= 0:
        return v
    if isinstance(v, str) and re.fullmatch(r"[0-9]+", v.strip()):
        return int(v.strip())
    return None


def _extract_tokens(obj):
    resp = obj.get("response")
    if not isinstance(resp, dict):
        return 0
    tc = _parse_nonneg_int(resp.get("tokenCount"))
    if tc is not None:
        return tc
    preds = resp.get("predictions")
    if isinstance(preds, list) and preds and isinstance(preds[0], dict):
        emb = preds[0].get("embeddings")
        if isinstance(emb, dict):
            stats = emb.get("statistics")
            if isinstance(stats, dict):
                tc = _parse_nonneg_int(stats.get("token_count"))
                if tc is not None:
                    return tc
    return 0


def parse_prediction(line, dim):
    """Return (key_tuple, floats, input_tokens, reject_reason); reject_reason is None when valid."""
    cc = context_tool()
    try:
        obj = json.loads(line)
    except ValueError:
        return None, None, 0, "not_json"
    if not isinstance(obj, dict):
        return None, None, 0, "not_json"

    tokens = _extract_tokens(obj)

    if obj.get("status"):
        return None, None, tokens, "status"

    key_str = obj.get("key")
    if not isinstance(key_str, str):
        return None, None, tokens, "invalid_key"
    m = cc.KEY.match(key_str)
    if not m:
        return None, None, tokens, "invalid_key"
    key = (m.group(1), int(m.group(2)), int(m.group(3)), m.group(4))

    resp = obj.get("response")
    if not isinstance(resp, dict):
        return key, None, tokens, "no_embedding"

    values = None
    emb = resp.get("embedding")
    if isinstance(emb, dict) and isinstance(emb.get("values"), list):
        values = emb["values"]
    else:
        preds = resp.get("predictions")
        if isinstance(preds, list) and preds and isinstance(preds[0], dict):
            emb2 = preds[0].get("embeddings")
            if isinstance(emb2, dict) and isinstance(emb2.get("values"), list):
                values = emb2["values"]
    if values is None:
        return key, None, tokens, "no_embedding"

    if len(values) != dim:
        return key, None, tokens, "wrong_dim"

    floats = []
    max_abs = 0.0
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return key, None, tokens, "non_finite"
        try:
            fv = float(v)
        except OverflowError:
            return key, None, tokens, "non_finite"
        if not math.isfinite(fv):
            return key, None, tokens, "non_finite"
        av = abs(fv)
        if av > max_abs:
            max_abs = av
        floats.append(fv)

    if max_abs == 0.0:
        return key, None, tokens, "zero_norm"

    sq = math.sumprod(floats, floats) if hasattr(math, "sumprod") else sum(x * x for x in floats)
    if not math.isfinite(sq) or sq <= 0.0:
        floats = [x / max_abs for x in floats]

    return key, floats, tokens, None


def cmd_ingest(opts, out, err):
    cc = context_tool()
    b = builder()
    index = opts["--index"]
    if cc.sealed_dir(index):
        raise cc.Refusal("sealed_index", f"{index}: its directory holds manifest.json (a sealed release, R31)")
    if cc.is_source_index(index):
        raise cc.Refusal(
            "source_index",
            f"{index} is the source index; ingest into a copy made by tools/build_embeddings.py --from (R31)",
        )
    try:
        text = pathlib.Path(opts["--predictions"]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise cc.Refusal("no_predictions", f"{opts['--predictions']}: {e.__class__.__name__}")

    embed_model = opts["--embed-model"]
    context_model = opts["--context-model"]
    prompt_version = cc.PROMPT_VERSION

    conn, names = open_index(index, write=True)
    try:
        _, meta_model, dim, dtype = read_meta(conn, names, index, require_all=True)
        if meta_model != embed_model:
            raise cc.Refusal(
                "model_mismatch",
                f"{index}: meta.model is {meta_model!r}, expected {embed_model!r}",
            )

        lookup = {}
        for chunk_id, path, a, b_line, sha in conn.execute(
            "SELECT id, path, start_line, end_line, sha256 FROM chunks"
        ):
            lookup.setdefault((path, a, b_line, sha[:12]), []).append((chunk_id, sha))

        candidates = []
        reasons = {}
        tin = 0
        for line in text.splitlines():
            if not line.strip():
                continue
            key, floats, tok, why = parse_prediction(line, dim)
            tin += tok
            if why is None:
                matches = lookup.get(key)
                if not matches or len(matches) != 1:
                    why = "unknown_key"
            if why is not None:
                reasons[why] = reasons.get(why, 0) + 1
                continue
            chunk_id, sha = matches[0]
            try:
                normed = b.l2_normalize(floats)
                blob = b.pack_vector(normed, dim=dim, dtype=dtype)
            except (ValueError, OverflowError, struct.error):
                reasons["non_finite"] = reasons.get("non_finite", 0) + 1
                continue
            candidates.append((chunk_id, key[0], key[1], key[2], sha, blob, tok))

        conn.isolation_level = None
        conn.execute("BEGIN IMMEDIATE")
        try:
            conn.execute(TABLE)
            done = {
                tuple(r)
                for r in conn.execute(
                    "SELECT path, start_line, end_line, sha256 FROM context_embed_done"
                    " WHERE embed_model=? AND context_model=? AND prompt_version=?",
                    (embed_model, context_model, prompt_version),
                )
            }
            ingested = 0
            for chunk_id, path, a, b_line, sha, blob, tok in candidates:
                dk = (path, a, b_line, sha)
                if dk in done:
                    continue
                done.add(dk)
                conn.execute("UPDATE chunks SET embedding = ? WHERE id = ?", (blob, chunk_id))
                conn.execute(
                    "INSERT INTO context_embed_done"
                    " (path, start_line, end_line, sha256, embed_model, context_model, prompt_version, input_tokens)"
                    " VALUES (?,?,?,?,?,?,?,?)",
                    (path, a, b_line, sha, embed_model, context_model, prompt_version, tok),
                )
                ingested += 1

            total_done = conn.execute(
                "SELECT COUNT(*) FROM context_embed_done"
                " WHERE embed_model=? AND context_model=? AND prompt_version=?",
                (embed_model, context_model, prompt_version),
            ).fetchone()[0]

            meta_updates = [
                ("normalized", "1"),
                ("context_embed_model", embed_model),
                ("context_embed_context_model", context_model),
                ("context_embed_prompt_version", prompt_version),
                ("context_embed_rows", str(total_done)),
            ]
            if ingested > 0:
                now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                meta_updates.append(("updated_at", now_iso))
            conn.executemany("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)", meta_updates)
            conn.execute("COMMIT")
        except BaseException:
            conn.execute("ROLLBACK")
            raise
    except sqlite3.Error as e:
        raise cc.Refusal("index_write", f"{index}: {e}")
    finally:
        conn.close()

    for why in sorted(reasons):
        err.write(f"context_embed: rejected {why}: {reasons[why]}\n")
    out.write(f"ingested: {ingested}, rejected: {sum(reasons.values())}, tokens in {tin}\n")
    return 0


COMMANDS = {"requests": cmd_requests, "ingest": cmd_ingest}


def main(argv=None, out=None, err=None):
    argv = sys.argv[1:] if argv is None else argv
    out = out or sys.stdout
    err = err or sys.stderr
    cc = context_tool()
    try:
        command, opts = parse(argv)
        return COMMANDS[command](opts, out, err)
    except cc.Refusal as e:
        err.write(f"context_embed: {e}\n")
        if e.code == "usage":
            err.write(USAGE)
        return 2


if __name__ == "__main__":
    sys.exit(main())
