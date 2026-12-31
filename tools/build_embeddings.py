"""Build an incremental Contextual Retrieval SQLite vector index for reference-docs.

  python3 -I -B tools/build_embeddings.py [--db PATH] [--roots LIST] [--dtype float16|float32] [--batch-size N] [--limit N]
  python3 -I -B tools/build_embeddings.py --chunks-only --from PREV_DB --db NEW_DB [--roots LIST]
  python3 -I -B tools/build_embeddings.py --repack-float16 [--db PATH]

Uses Python 3 standard library only (zero external packages). Calls Vertex AI
`gemini-embedding-001` (us-central1, outputDimensionality=768, task_type=RETRIEVAL_DOCUMENT)
via `gcloud auth application-default print-access-token` (with HOME=/root fallback when
/root/.config/gcloud/application_default_credentials.json exists; never prints tokens).

Grounded in Anthropic's Contextual Retrieval (anthropic/writing/engineering/contextual-retrieval.md:71-81):
each chunk is prefixed with `[root | source_class | title | heading_path | date]` before embedding,
and stored as an L2-normalized 768-dim float16 (`struct.pack('768e', ...)`, default) or float32
(`struct.pack('768f', ...)`) blob alongside exact 1-based `start_line..end_line` and file `sha256`
for incremental updates. Use `--repack-float16` to atomically convert an existing float32 DB to
float16 offline with zero API calls ($0.00).
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import math
import os
import pathlib
import random
import re
import sqlite3
import struct
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

CORPUS_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_DB = pathlib.Path("/var/lib/agent-platform/corpus-vectors.sqlite")
DEFAULT_PROJECT = (
    os.environ.get("VERTEX_PROJECT")
    or os.environ.get("GOOGLE_CLOUD_PROJECT")
    or "project-7a7ef156-6ea9-43dd-a46"
)
DEFAULT_LOCATION = "us-central1"
DEFAULT_MODEL = "gemini-embedding-001"
DEFAULT_DIM = 768
VALID_DTYPES = ("float16", "float32")
DEFAULT_DTYPE = "float16"
DTYPE_STRUCT_FMT = {"float16": "e", "float32": "f"}
VALID_ROOTS = ("palantir", "anthropic", "docs", "theory", "youtube")
SKIP_DIRS = frozenset({"raw", "index", "maps", "text", "sources"})
COST_PER_MILLION_TOKENS = 0.15

TARGET_MIN_CHARS = 1200
TARGET_MAX_CHARS = 2000
HARD_MAX_EMBED_CHARS = 4000
MAX_BATCH_CHARS = 45000

API_BODY = re.compile(r"\n(?:## Content as served|Content as served \([^)\n]*\), as JSON: )")
HEADING = re.compile(r"(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*\Z")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
CHANGE_COPY = re.compile(r"palantir/docs/[^/]+/(?:announcements|release-notes)/[^/]+\.md\Z")
YT_DATE = re.compile(r"/([0-9]{4}-[0-9]{2}-[0-9]{2})-[^/]+\.md\Z")
ADC_ROOT_PATH = pathlib.Path("/root/.config/gcloud/application_default_credentials.json")


def read_jsonl(path):
    out = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return out
    for line in text.splitlines():
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict):
            out.append(obj)
    return out


def load_root_records(corpus_root, root_name):
    if root_name not in ("palantir", "anthropic"):
        return {}, {}
    p = corpus_root / root_name
    manifest = {
        r["path"]: r
        for r in read_jsonl(p / "index" / "manifest.jsonl")
        if isinstance(r.get("path"), str)
    }
    dates = {
        r["url"]: r["date_published"]
        for r in read_jsonl(p / "index" / "sources.jsonl")
        if isinstance(r.get("url"), str) and isinstance(r.get("date_published"), str)
    }
    return manifest, dates


def front_matter(lines):
    """Return (top-level key -> value dict, 0-based index of first line after front matter)."""
    if not lines or lines[0].rstrip() != "---":
        return {}, 0
    fm = {}
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return fm, i + 1
        m = re.match(r"([A-Za-z_][A-Za-z0-9_-]*):(.*)\Z", lines[i])
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm[m.group(1)] = v
    return {}, 0


def outline(lines, start):
    """Return (paths, heads): heading path tuple per line index and list of (line_idx, level)."""
    path, fence = (), None
    paths, heads = [], []
    for i, line in enumerate(lines):
        if i >= start:
            f = FENCE.match(line)
            if fence is None and f:
                fence = f.group(1)[0]
            elif fence is not None and f and f.group(1)[0] == fence:
                fence = None
            elif fence is None:
                m = HEADING.match(line)
                if m:
                    level = len(m.group(1))
                    path = tuple(h for h in path if h[0] < level) + ((level, m.group(2).strip()),)
                    heads.append((i, level))
        paths.append(path)
    return paths, heads


def searchable_region(rel, lines, start, paths, heads):
    """Return [first, end) 0-based searchable line range (talks -> ## Transcript only)."""
    if not rel.startswith("palantir/talks/"):
        return start, len(lines)
    for k, (i, level) in enumerate(heads):
        if level == 2 and paths[i][-1] == (2, "Transcript"):
            end = next((j for j, lv in heads[k + 1:] if lv <= 2), len(lines))
            return i + 1, end
    return 0, 0


def classify_file(root_name, rel):
    if root_name == "palantir":
        if rel.startswith("palantir/docs/"):
            if CHANGE_COPY.match(rel):
                return "announcement" if "/announcements/" in rel else "release note"
            return "documentation"
        if rel.startswith("palantir/writing/community/"):
            return "community"
        if rel.startswith("palantir/writing/"):
            return "writing"
        return "talk transcript"
    if root_name == "anthropic":
        sub = rel[len("anthropic/writing/"):].rsplit("/", 1)[0] if rel.startswith("anthropic/writing/") else ""
        return f"writing: {sub}" if sub else "writing"
    if root_name == "docs":
        name = rel.rsplit("/", 1)[-1]
        return "synthesis" if name.startswith("00-") else "docs"
    if root_name == "theory":
        return "theory note"
    if root_name == "youtube":
        return "transcript"
    return root_name


def extract_date(root_name, rel, rec, fm, dates):
    if root_name == "anthropic":
        d = dates.get(rec.get("source") or "")
        c = rec.get("copied") or fm.get("date_copied")
        return (f"published {d}" if d else "undated") + (f", copied {c}" if c else "")
    if root_name == "palantir":
        if rel.startswith("palantir/talks/"):
            d = fm.get("date") or dates.get(rec.get("source") or fm.get("url") or "")
            event = fm.get("event") or rel.split("/")[2]
            return f"{event}, {d}" if d else f"{event}, undated"
        d = rec.get("copied") or fm.get("date_copied")
        return f"copied {d}" if d else "undated"
    if root_name == "youtube":
        d = fm.get("upload_date")
        if not d:
            m = YT_DATE.search(rel)
            d = m.group(1) if m else ""
        ch = fm.get("channel") or (rel.split("/")[1] if "/" in rel else "")
        if ch and d:
            return f"{ch}, {d}"
        return d or ch or "undated"
    if root_name == "theory":
        return fm.get("written") or "undated"
    d = fm.get("date") or fm.get("date_copied") or ""
    return d or "undated"


def extract_title(rel, rec, fm, lines, heads):
    title = (rec.get("title") or fm.get("title") or "").strip()
    if title:
        return title
    for i, level in heads:
        if level == 1:
            m = HEADING.match(lines[i])
            if m and m.group(2).strip():
                return m.group(2).strip()
    return pathlib.Path(rel).stem


def discover_files(corpus_root, roots):
    """Yield (root_name, rel_posix, manifest_rec, dates_map) in deterministic byte order."""
    out = []
    for root_name in roots:
        manifest, dates = load_root_records(corpus_root, root_name)
        if root_name == "palantir":
            scan_dirs = [corpus_root / "palantir" / sub for sub in ("docs", "writing", "talks")]
        elif root_name == "anthropic":
            scan_dirs = [corpus_root / "anthropic" / "writing"]
        elif root_name == "docs":
            scan_dirs = [corpus_root / "docs"]
        elif root_name in ("theory", "youtube"):
            scan_dirs = [corpus_root / root_name]
        else:
            continue

        rels = []
        for base in scan_dirs:
            if not base.is_dir():
                continue
            for p in base.rglob("*.md"):
                if not p.is_file():
                    continue
                rel = p.relative_to(corpus_root).as_posix()
                parts = rel.split("/")
                if any(part in SKIP_DIRS for part in parts[:-1]):
                    continue
                if root_name == "palantir" and rel.startswith("palantir/talks/"):
                    subparts = parts[1:]  # talks/...
                    if len(subparts) == 2 or subparts[-1] in ("README.md", "INDEX.md"):
                        continue
                if root_name == "theory" and parts[-1] == "README.md":
                    continue
                if root_name == "youtube":
                    if parts[-1] in ("README.md", "INDEX.md"):
                        continue
                if manifest.get(rel, {}).get("same_as"):
                    continue
                rels.append(rel)

        rels = sorted(set(rels), key=lambda s: s.encode("utf-8"))
        for rel in rels:
            out.append((root_name, rel, manifest.get(rel, {}), dates))
    return out


def _trim_span(lines, a, b):
    """Trim leading and trailing blank lines in 0-based inclusive [a, b]."""
    while a <= b and not lines[a].strip():
        a += 1
    while b >= a and not lines[b].strip():
        b -= 1
    return a, b


def _split_large_section(lines, a, b, target_min=TARGET_MIN_CHARS, target_max=TARGET_MAX_CHARS):
    """Split 0-based inclusive [a, b] into line ranges of ~target_min..target_max chars."""
    # Group lines into paragraphs separated by blank lines
    paras = []
    i = a
    while i <= b:
        while i <= b and not lines[i].strip():
            i += 1
        if i > b:
            break
        p_start = i
        while i <= b and lines[i].strip():
            i += 1
        p_end = i - 1
        paras.append((p_start, p_end))

    if not paras:
        return []

    spans = []
    cur_start = None
    cur_end = None
    cur_chars = 0

    def flush():
        nonlocal cur_start, cur_end, cur_chars
        if cur_start is not None:
            ta, tb = _trim_span(lines, cur_start, cur_end)
            if ta <= tb:
                spans.append((ta, tb))
            cur_start = None
            cur_end = None
            cur_chars = 0

    for p_start, p_end in paras:
        p_text_len = sum(len(lines[j]) + 1 for j in range(p_start, p_end + 1))
        if cur_start is not None and cur_chars + p_text_len > target_max and cur_chars >= target_min // 2:
            flush()
        if p_text_len <= target_max:
            if cur_start is None:
                cur_start, cur_end, cur_chars = p_start, p_end, p_text_len
            elif cur_chars + p_text_len <= target_max:
                cur_end = p_end
                cur_chars += p_text_len + 1
            else:
                flush()
                cur_start, cur_end, cur_chars = p_start, p_end, p_text_len
        else:
            # Split an oversized paragraph on line boundaries
            flush()
            l_start = p_start
            l_chars = 0
            for j in range(p_start, p_end + 1):
                ll = len(lines[j]) + 1
                if l_chars > 0 and l_chars + ll > target_max:
                    ta, tb = _trim_span(lines, l_start, j - 1)
                    if ta <= tb:
                        spans.append((ta, tb))
                    l_start = j
                    l_chars = ll
                else:
                    l_chars += ll
            ta, tb = _trim_span(lines, l_start, p_end)
            if ta <= tb:
                spans.append((ta, tb))

    flush()
    return spans


def chunk_file(corpus_root, root_name, rel, rec, dates):
    """Chunk one markdown file into Contextual Retrieval chunks with exact 1-based line ranges.

    Returns (sha256_hex, total_line_count, list_of_chunk_dicts).
    """
    raw = (corpus_root / rel).read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    total_lines = raw.count(b"\n") + (1 if raw and not raw.endswith(b"\n") else 0)
    text = raw.decode("utf-8", errors="replace")
    if "/api/" in rel:
        cut = API_BODY.search(text)
        if cut:
            text = text[:cut.start()]
    lines = text.split("\n")
    fm, start = front_matter(lines)
    paths, heads = outline(lines, start)
    first, end = searchable_region(rel, lines, start, paths, heads)
    if first >= end:
        return sha256, total_lines, []

    source_class = classify_file(root_name, rel)
    doc_date = extract_date(root_name, rel, rec, fm, dates)
    title = extract_title(rel, rec, fm, lines, heads)

    # Identify heading positions within [first, end)
    in_heads = [i for i, _ in heads if first <= i < end]
    cuts = []
    if not in_heads or in_heads[0] > first:
        cuts.append(first)
    cuts.extend(in_heads)
    cuts.append(end)

    raw_sections = []
    for sa, next_sa in zip(cuts, cuts[1:]):
        sb = next_sa - 1
        ta, tb = _trim_span(lines, sa, sb)
        if ta > tb:
            continue
        # Skip heading-only wrapper section with zero body lines when followed by another heading
        non_head = [j for j in range(ta, tb + 1) if lines[j].strip() and not HEADING.match(lines[j])]
        if not non_head and next_sa < end:
            continue
        head_path = " › ".join(h for _, h in paths[ta]) or title or "(no heading)"
        body_len = sum(len(lines[j]) + 1 for j in range(ta, tb + 1))
        raw_sections.append((ta, tb, head_path, body_len))

    # Merge small consecutive sibling sections under the same H2 parent to hit ~1,200-2,000 chars/chunk,
    # while never merging separate dated H2 entries in announcements/release-notes.
    is_change = bool(CHANGE_COPY.match(rel))
    merged = []
    for sec in raw_sections:
        ta, tb, head_path, body_len = sec
        can_merge = False
        if merged:
            pa, pb, phead, plen = merged[-1]
            p_parts = phead.split(" › ")
            c_parts = head_path.split(" › ")
            same_h2 = len(p_parts) >= 2 and len(c_parts) >= 2 and p_parts[:2] == c_parts[:2]
            same_h1 = p_parts[0] == c_parts[0]
            if plen + body_len + 1 <= TARGET_MAX_CHARS:
                if same_h2 and (plen < TARGET_MIN_CHARS or body_len < 400):
                    can_merge = True
                elif not is_change and same_h1 and plen < 450 and body_len < 900:
                    can_merge = True
        if can_merge:
            pa, pb, phead, plen = merged[-1]
            # Keep the shared ancestor heading (or richer heading if one is prefix of the other)
            if head_path.startswith(phead):
                combined_head = phead
            elif phead.startswith(head_path):
                combined_head = head_path
            else:
                p_parts = phead.split(" › ")
                c_parts = head_path.split(" › ")
                common = []
                for x, y in zip(p_parts, c_parts):
                    if x == y:
                        common.append(x)
                    else:
                        break
                combined_head = " › ".join(common) if common else phead
            merged[-1] = (pa, tb, combined_head, plen + body_len + 1)
        else:
            merged.append(sec)

    chunks = []
    for sa, sb, head_path, body_len in merged:
        if body_len <= TARGET_MAX_CHARS:
            sub_spans = [(sa, sb)]
        else:
            sub_spans = _split_large_section(lines, sa, sb)

        for ca, cb in sub_spans:
            body_lines = lines[ca:cb + 1]
            body = "\n".join(body_lines).strip()
            if not body:
                continue
            if len(body) > HARD_MAX_EMBED_CHARS:
                body = body[:HARD_MAX_EMBED_CHARS]
            prefix = f"[{root_name} | {source_class} | {title} | {head_path} | {doc_date}]"
            embed_text = f"{prefix}\n{body}"
            # First non-empty, non-heading line for quick preview
            preview = next(
                (ln.strip() for ln in body_lines if ln.strip() and not HEADING.match(ln)),
                body_lines[0].strip(),
            )[:300]
            chunks.append(
                {
                    "path": rel,
                    "root": root_name,
                    "start_line": ca + 1,
                    "end_line": cb + 1,
                    "heading": head_path,
                    "source_class": source_class,
                    "doc_date": doc_date,
                    "sha256": sha256,
                    "preview": preview,
                    "embed_text": embed_text,
                }
            )
    return sha256, total_lines, chunks


class TokenProvider:
    """Thread-safe gcloud ADC access-token provider (never prints tokens)."""

    def __init__(self, ttl_seconds=2700):
        self._lock = threading.Lock()
        self._token = None
        self._expires_at = 0.0
        self._ttl = ttl_seconds

    def _fetch(self):
        envs = []
        base_env = dict(os.environ)
        cur_adc = pathlib.Path(base_env.get("HOME", "")) / ".config/gcloud/application_default_credentials.json"
        if not cur_adc.is_file() and ADC_ROOT_PATH.is_file():
            root_env = dict(base_env)
            root_env["HOME"] = "/root"
            envs.append(root_env)
            envs.append(base_env)
        else:
            envs.append(base_env)
            if ADC_ROOT_PATH.is_file():
                root_env = dict(base_env)
                root_env["HOME"] = "/root"
                envs.append(root_env)

        last_err = None
        for env in envs:
            try:
                proc = subprocess.run(
                    ["gcloud", "auth", "application-default", "print-access-token"],
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=30,
                    check=True,
                )
                tok = proc.stdout.strip()
                if tok:
                    return tok
            except (subprocess.SubprocessError, OSError) as exc:
                last_err = str(exc)
        raise RuntimeError(f"failed to obtain gcloud ADC access token ({last_err or 'empty token'})")

    def get(self):
        with self._lock:
            now = time.monotonic()
            if self._token and now < self._expires_at:
                return self._token
            self._token = self._fetch()
            self._expires_at = now + self._ttl
            return self._token

    def invalidate(self):
        with self._lock:
            self._token = None
            self._expires_at = 0.0


def l2_normalize(values):
    if hasattr(math, "sumprod"):
        sq = math.sumprod(values, values)
    else:
        sq = sum(x * x for x in values)
    norm = math.sqrt(sq)
    if norm > 0.0:
        inv = 1.0 / norm
        return [x * inv for x in values]
    return list(values)


def pack_vector(values, dim=DEFAULT_DIM, dtype=DEFAULT_DTYPE):
    if dtype not in DTYPE_STRUCT_FMT:
        raise ValueError(f"unsupported dtype {dtype!r}; valid: {', '.join(VALID_DTYPES)}")
    normed = l2_normalize(values)
    if len(normed) != dim:
        raise ValueError(f"expected embedding dimension {dim}, got {len(normed)}")
    return struct.pack(f"{dim}{DTYPE_STRUCT_FMT[dtype]}", *normed)


def embed_batch(texts, token_provider, url, dim=DEFAULT_DIM, task_type="RETRIEVAL_DOCUMENT", dtype=DEFAULT_DTYPE):
    """Embed a list of texts via Vertex AI predict; auto-splits on HTTP 400 and retries 429/5xx.

    Returns (list_of_blobs, total_tokens).
    """
    if not texts:
        return [], 0

    payload = json.dumps(
        {
            "instances": [{"content": t, "task_type": task_type} for t in texts],
            "parameters": {"outputDimensionality": dim},
        }
    ).encode("utf-8")

    max_retries = 6
    for attempt in range(max_retries):
        token = token_provider.get()
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            preds = body.get("predictions", [])
            if len(preds) != len(texts):
                raise RuntimeError(f"prediction count mismatch: got {len(preds)}, expected {len(texts)}")
            blobs = []
            tokens = 0
            for pred, txt in zip(preds, texts):
                emb = pred["embeddings"]
                blobs.append(pack_vector(emb["values"], dim=dim, dtype=dtype))
                stats = emb.get("statistics") or {}
                tokens += int(stats.get("token_count") or max(1, len(txt) // 4))
            return blobs, tokens
        except urllib.error.HTTPError as exc:
            code = exc.code
            err_body = exc.read().decode("utf-8", errors="replace")[:300]
            if code == 401 and attempt < 2:
                token_provider.invalidate()
                continue
            if code == 400:
                if len(texts) > 1:
                    mid = len(texts) // 2
                    b1, t1 = embed_batch(
                        texts[:mid], token_provider, url, dim=dim, task_type=task_type, dtype=dtype
                    )
                    b2, t2 = embed_batch(
                        texts[mid:], token_provider, url, dim=dim, task_type=task_type, dtype=dtype
                    )
                    return b1 + b2, t1 + t2
                if len(texts[0]) > 400:
                    shorter = [texts[0][: int(len(texts[0]) * 0.7)]]
                    return embed_batch(
                        shorter, token_provider, url, dim=dim, task_type=task_type, dtype=dtype
                    )
                raise RuntimeError(f"Vertex AI HTTP 400 on single chunk: {err_body}") from None
            if code in (429, 500, 502, 503, 504) and attempt + 1 < max_retries:
                delay = min(30.0, (1.5 ** attempt) + random.uniform(0.1, 0.7))
                time.sleep(delay)
                continue
            raise RuntimeError(f"Vertex AI HTTP {code}: {err_body}") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            if attempt + 1 < max_retries:
                delay = min(30.0, (1.5 ** attempt) + random.uniform(0.1, 0.7))
                time.sleep(delay)
                continue
            raise RuntimeError(f"Vertex AI network error: {exc}") from None

    raise RuntimeError("Vertex AI embedding failed after retries")


def init_db(db_path, model=DEFAULT_MODEL, dim=DEFAULT_DIM, dtype=DEFAULT_DTYPE):
    if dtype not in DTYPE_STRUCT_FMT:
        raise ValueError(f"unsupported dtype {dtype!r}; valid: {', '.join(VALID_DTYPES)}")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS files (
            path TEXT PRIMARY KEY,
            root TEXT NOT NULL,
            sha256 TEXT NOT NULL,
            line_count INTEGER NOT NULL,
            chunk_count INTEGER NOT NULL,
            indexed_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL,
            root TEXT NOT NULL,
            start_line INTEGER NOT NULL,
            end_line INTEGER NOT NULL,
            heading TEXT NOT NULL,
            source_class TEXT NOT NULL,
            doc_date TEXT NOT NULL,
            sha256 TEXT NOT NULL,
            preview TEXT NOT NULL,
            embedding BLOB NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_chunks_path ON chunks(path);
        CREATE INDEX IF NOT EXISTS idx_chunks_root ON chunks(root);
        """
    )
    meta_rows = [
        ("schema_version", "1"),
        ("model", model),
        ("dim", str(dim)),
        ("dtype", dtype),
        ("normalized", "1"),
    ]
    conn.executemany("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)", meta_rows)
    conn.commit()
    return conn


def repack_float16(db_path):
    """Atomically convert an existing float32 SQLite vector DB to float16 offline ($0 API calls).

    Streams chunks into a fresh sibling SQLite DB (so disk size drops ~50% immediately with no
    freelist bloat), preserves all row IDs, files, and metadata, and swaps atomically via os.replace.
    """
    db_path = pathlib.Path(db_path)
    if not db_path.is_file():
        raise FileNotFoundError(f"vector DB not found: {db_path}")

    t0 = time.perf_counter()
    src = sqlite3.connect(str(db_path))
    try:
        try:
            src.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        except sqlite3.OperationalError:
            pass
        before_bytes = db_path.stat().st_size
        meta = dict(src.execute("SELECT key, value FROM meta").fetchall())
        dim = int(meta.get("dim", DEFAULT_DIM))
        f32_bytes = dim * 4
        f16_bytes = dim * 2
        unpack_f32 = struct.Struct(f"{dim}f").unpack
        pack_f16 = struct.Struct(f"{dim}e").pack

        tmp_path = db_path.with_name(f".{db_path.name}.repack.{os.getpid()}.tmp")
        if tmp_path.exists():
            tmp_path.unlink()

        dst = sqlite3.connect(str(tmp_path))
        converted = 0
        already_f16 = 0
        total_chunks = 0
        try:
            dst.execute("PRAGMA journal_mode=MEMORY")
            dst.execute("PRAGMA synchronous=OFF")
            dst.executescript(
                """
                CREATE TABLE meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                CREATE TABLE files (
                    path TEXT PRIMARY KEY,
                    root TEXT NOT NULL,
                    sha256 TEXT NOT NULL,
                    line_count INTEGER NOT NULL,
                    chunk_count INTEGER NOT NULL,
                    indexed_at TEXT NOT NULL
                );
                CREATE TABLE chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    path TEXT NOT NULL,
                    root TEXT NOT NULL,
                    start_line INTEGER NOT NULL,
                    end_line INTEGER NOT NULL,
                    heading TEXT NOT NULL,
                    source_class TEXT NOT NULL,
                    doc_date TEXT NOT NULL,
                    sha256 TEXT NOT NULL,
                    preview TEXT NOT NULL,
                    embedding BLOB NOT NULL
                );
                """
            )
            file_rows = src.execute(
                "SELECT path, root, sha256, line_count, chunk_count, indexed_at FROM files"
            ).fetchall()
            if file_rows:
                dst.executemany(
                    "INSERT INTO files(path, root, sha256, line_count, chunk_count, indexed_at) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    file_rows,
                )

            cur = src.execute(
                "SELECT id, path, root, start_line, end_line, heading, "
                "source_class, doc_date, sha256, preview, embedding FROM chunks ORDER BY id"
            )
            while True:
                batch = cur.fetchmany(4096)
                if not batch:
                    break
                out_rows = []
                for r in batch:
                    blob = r[10]
                    blen = len(blob) if blob is not None else 0
                    if blen == f32_bytes:
                        new_blob = pack_f16(*unpack_f32(blob))
                        converted += 1
                    elif blen == f16_bytes:
                        new_blob = blob
                        already_f16 += 1
                    else:
                        raise ValueError(
                            f"unexpected embedding blob size {blen} for chunk id={r[0]} "
                            f"(expected {f32_bytes} or {f16_bytes} for dim={dim})"
                        )
                    out_rows.append((*r[:10], new_blob))
                dst.executemany(
                    """
                    INSERT INTO chunks(
                        id, path, root, start_line, end_line, heading,
                        source_class, doc_date, sha256, preview, embedding
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    out_rows,
                )
                total_chunks += len(out_rows)

            dst.execute("CREATE INDEX idx_chunks_path ON chunks(path)")
            dst.execute("CREATE INDEX idx_chunks_root ON chunks(root)")
            now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            meta["dtype"] = "float16"
            meta["repacked_at"] = now_iso
            dst.executemany(
                "INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)",
                list(meta.items()),
            )
            dst.commit()
            dst.execute("PRAGMA journal_mode=DELETE")
            dst.execute("PRAGMA synchronous=NORMAL")
            dst.close()
        except Exception:
            dst.close()
            try:
                tmp_path.unlink()
            except OSError:
                pass
            raise
    finally:
        src.close()

    os.replace(tmp_path, db_path)
    for suffix in ("-wal", "-shm"):
        sidecar = pathlib.Path(str(db_path) + suffix)
        try:
            sidecar.unlink()
        except FileNotFoundError:
            pass

    after_bytes = db_path.stat().st_size
    elapsed = time.perf_counter() - t0
    return {
        "db": str(db_path),
        "dim": dim,
        "total_chunks": total_chunks,
        "converted": converted,
        "already_float16": already_f16,
        "before_bytes": before_bytes,
        "after_bytes": after_bytes,
        "elapsed_s": elapsed,
    }


def build_batches(chunk_items, batch_size, max_batch_chars=MAX_BATCH_CHARS):
    """Group chunk items into batches respecting both batch_size and max_batch_chars."""
    batches = []
    cur = []
    cur_chars = 0
    for item in chunk_items:
        n = len(item["embed_text"])
        if cur and (len(cur) >= batch_size or cur_chars + n > max_batch_chars):
            batches.append(cur)
            cur = []
            cur_chars = 0
        cur.append(item)
        cur_chars += n
    if cur:
        batches.append(cur)
    return batches


def parse_args(argv):
    p = argparse.ArgumentParser(
        description="Build incremental Contextual Retrieval SQLite vector DB for reference-docs."
    )
    p.add_argument("--db", type=pathlib.Path, default=DEFAULT_DB, help="SQLite vector DB path")
    p.add_argument("--from", dest="from_db", type=pathlib.Path, help="Copy an existing compatible index first")
    p.add_argument(
        "--roots",
        default=",".join(VALID_ROOTS),
        help="Comma-separated roots to index (subset of palantir,anthropic,docs,theory,youtube)",
    )
    p.add_argument("--batch-size", type=int, default=25, help="Chunks per Vertex AI predict call (default 25)")
    p.add_argument("--workers", type=int, default=4, help="Concurrent Vertex AI worker threads (default 4)")
    p.add_argument("--limit", type=int, default=None, help="Max files to process (for testing)")
    p.add_argument("--project", default=DEFAULT_PROJECT, help="GCP project ID for Vertex AI")
    p.add_argument("--location", default=DEFAULT_LOCATION, help="Vertex AI location (default us-central1)")
    p.add_argument("--model", default=DEFAULT_MODEL, help="Vertex AI embedding model")
    p.add_argument("--dim", type=int, default=DEFAULT_DIM, help="Output dimensionality (default 768)")
    p.add_argument(
        "--dtype",
        choices=VALID_DTYPES,
        default=DEFAULT_DTYPE,
        help="Embedding storage dtype (default float16; float32 for legacy full precision)",
    )
    p.add_argument(
        "--repack-float16",
        action="store_true",
        help="Atomically convert an existing float32 vector DB to float16 offline ($0 API calls)",
    )
    p.add_argument(
        "--chunks-only",
        action="store_true",
        help="Chunk new and changed files with zero vectors and no context (no network, no credentials)",
    )
    p.add_argument("--corpus-root", type=pathlib.Path, default=CORPUS_ROOT, help="Corpus root directory")
    p.add_argument("--dry-run", action="store_true", help="Scan and chunk only; do not call Vertex AI or write DB")
    args = p.parse_args(argv)
    roots = [r.strip() for r in args.roots.split(",") if r.strip()]
    bad = [r for r in roots if r not in VALID_ROOTS]
    if not roots or bad:
        p.error(f"invalid --roots {bad!r}; valid: {', '.join(VALID_ROOTS)}")
    if args.batch_size < 1:
        p.error("--batch-size must be >= 1")
    if args.workers < 1:
        p.error("--workers must be >= 1")
    if args.limit is not None and args.limit < 1:
        p.error("--limit must be >= 1")
    args.roots = roots
    return args


def _is_zero_vector(blob, dim=None, dtype=None):
    if not blob:
        return True
    if not any(blob):
        return True
    blen = len(blob)
    if dim is not None and dtype in DTYPE_STRUCT_FMT:
        width = 2 if dtype == "float16" else 4
        if blen == dim * width:
            return not any(struct.unpack(f"{dim}{DTYPE_STRUCT_FMT[dtype]}", blob))
    if blen % 4 == 0:
        return not any(struct.unpack(f"{blen // 4}f", blob))
    if blen % 2 == 0:
        return not any(struct.unpack(f"{blen // 2}e", blob))
    return False


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    t0 = time.monotonic()
    target = args.db.resolve()
    if target.name == "index.sqlite" and (target.parent / "manifest.json").exists():
        sys.stderr.write("build_embeddings: served_release_is_read_only\n")
        return 2
    if args.chunks_only and (
        target == DEFAULT_DB.resolve()
        or (target.exists() and DEFAULT_DB.exists() and os.path.samefile(target, DEFAULT_DB))
    ):
        sys.stderr.write("build_embeddings: source_index\n")
        return 2
    copied = False
    if args.from_db is not None:
        if target.exists():
            sys.stderr.write("build_embeddings: from_db_exists\n")
            return 2
        try:
            source = sqlite3.connect(args.from_db.resolve().as_uri() + "?mode=ro", uri=True)
            try:
                meta = dict(source.execute("SELECT key, value FROM meta"))
                if (meta.get("model"), meta.get("dim"), meta.get("dtype", "float32")) != (args.model, str(args.dim), args.dtype):
                    sys.stderr.write("build_embeddings: from_recipe_differs\n")
                    return 2
                if not args.dry_run:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    dest = sqlite3.connect(str(target))
                    try:
                        source.backup(dest)
                        dest.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('updated_at', ?)",
                                     (datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),))
                        dest.commit()
                    finally:
                        dest.close()
                    copied = True
            finally:
                source.close()
        except (OSError, sqlite3.Error) as exc:
            sys.stderr.write(f"build_embeddings: {exc}\n")
            return 2

    if args.repack_float16:
        try:
            stats = repack_float16(args.db)
        except (FileNotFoundError, ValueError, sqlite3.Error) as exc:
            sys.stderr.write(f"repack_float16: {exc}\n")
            return 2
        before_mb = stats["before_bytes"] / (1024 * 1024)
        after_mb = stats["after_bytes"] / (1024 * 1024)
        saved_pct = (
            (1.0 - stats["after_bytes"] / stats["before_bytes"]) * 100.0
            if stats["before_bytes"] > 0
            else 0.0
        )
        print(
            f"repack_float16: {stats['converted']:,} converted, {stats['already_float16']:,} already float16 "
            f"({stats['total_chunks']:,} chunks, dim={stats['dim']}) | "
            f"{before_mb:.2f} MB -> {after_mb:.2f} MB (-{saved_pct:.1f}%) | "
            f"$0.00 API calls | {stats['elapsed_s']:.2f}s"
        )
        return 0

    discovered = discover_files(args.corpus_root, args.roots)
    if args.limit is not None:
        discovered = discovered[: args.limit]

    if args.dry_run:
        total_chunks = 0
        total_chars = 0
        by_root = {r: [0, 0] for r in args.roots}
        for root_name, rel, rec, dates in discovered:
            _, _, chunks = chunk_file(args.corpus_root, root_name, rel, rec, dates)
            total_chunks += len(chunks)
            total_chars += sum(len(c["embed_text"]) for c in chunks)
            by_root[root_name][0] += 1
            by_root[root_name][1] += len(chunks)
        est_tokens = total_chars / 4.0
        est_cost = (est_tokens / 1_000_000.0) * COST_PER_MILLION_TOKENS
        elapsed = time.monotonic() - t0
        print(f"dry-run: {len(discovered)} files, {total_chunks} chunks, ~{int(est_tokens):,} est tokens, ~${est_cost:.4f} USD ({elapsed:.2f}s)")
        for r, (nf, nc) in by_root.items():
            print(f"  {r}: {nf} files, {nc} chunks")
        return 0

    conn = init_db(args.db, model=args.model, dim=args.dim, dtype=args.dtype)
    placeholders = ",".join("?" for _ in args.roots)
    existing = dict(
        conn.execute(
            f"SELECT path, sha256 FROM files WHERE root IN ({placeholders})",
            args.roots,
        ).fetchall()
    )

    discovered_paths = {rel for _, rel, _, _ in discovered}
    deleted_count = 0
    if args.limit is None:
        to_delete = [p for p in existing if p not in discovered_paths]
        if to_delete:
            for i in range(0, len(to_delete), 500):
                sl = to_delete[i: i + 500]
                ph = ",".join("?" for _ in sl)
                conn.execute(f"DELETE FROM chunks WHERE path IN ({ph})", sl)
                conn.execute(f"DELETE FROM files WHERE path IN ({ph})", sl)
            conn.commit()
            deleted_count = len(to_delete)

    zero_paths = set()
    zero_vector_count = 0
    if not args.chunks_only:
        cur = conn.execute(
            f"SELECT path, embedding FROM chunks WHERE root IN ({placeholders})",
            args.roots,
        )
        while batch := cur.fetchmany(4096):
            for p, blob in batch:
                if _is_zero_vector(blob, args.dim, args.dtype):
                    zero_paths.add(p)
                    zero_vector_count += 1

    pending_files = []
    skipped_files = 0
    for root_name, rel, rec, dates in discovered:
        raw = (args.corpus_root / rel).read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        if existing.get(rel) == sha and rel not in zero_paths:
            skipped_files += 1
            continue
        pending_files.append((root_name, rel, rec, dates))

    if copied or deleted_count:
        conn.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('updated_at', ?)",
                     (datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),))
        conn.commit()
    if not pending_files:
        total_chunks_db = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        total_files_db = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
        if args.chunks_only:
            cur = conn.execute(
                f"SELECT embedding FROM chunks WHERE root IN ({placeholders})",
                args.roots,
            )
            while batch := cur.fetchmany(4096):
                for (blob,) in batch:
                    if _is_zero_vector(blob, args.dim, args.dtype):
                        zero_vector_count += 1
        conn.close()
        elapsed = time.monotonic() - t0
        zero_note = f", {zero_vector_count} zero vectors remain" if zero_vector_count else ""
        print(
            f"build_embeddings: up to date ({skipped_files} skipped, {deleted_count} deleted{zero_note}; "
            f"DB has {total_files_db} files, {total_chunks_db} chunks) in {elapsed:.2f}s"
        )
        return 0

    def write_wave(wave_file_meta, chunk_rows):
        now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        wave_paths = [m[0] for m in wave_file_meta]
        with conn:
            if wave_paths:
                ph = ",".join("?" for _ in wave_paths)
                conn.execute(f"DELETE FROM chunks WHERE path IN ({ph})", wave_paths)
            if chunk_rows:
                conn.executemany(
                    """
                    INSERT INTO chunks(
                        path, root, start_line, end_line, heading,
                        source_class, doc_date, sha256, preview, embedding
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    chunk_rows,
                )
            conn.executemany(
                """
                INSERT OR REPLACE INTO files(path, root, sha256, line_count, chunk_count, indexed_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                [(p, r, s, lc, cc, now_iso) for (p, r, s, lc, cc) in wave_file_meta],
            )

    indexed_files = 0
    indexed_chunks = 0
    total_tokens = 0
    wave_size = 200

    if args.chunks_only:
        zero_blob = bytes(args.dim * (2 if args.dtype == "float16" else 4))
        for w_start in range(0, len(pending_files), wave_size):
            wave = pending_files[w_start: w_start + wave_size]
            wave_file_meta = []
            wave_chunks = []
            for root_name, rel, rec, dates in wave:
                sha, line_count, chunks = chunk_file(args.corpus_root, root_name, rel, rec, dates)
                wave_file_meta.append((rel, root_name, sha, line_count, len(chunks)))
                wave_chunks.extend(chunks)
            chunk_rows = [
                (
                    item["path"],
                    item["root"],
                    item["start_line"],
                    item["end_line"],
                    item["heading"],
                    item["source_class"],
                    item["doc_date"],
                    item["sha256"],
                    item["preview"],
                    zero_blob,
                )
                for item in wave_chunks
            ]
            write_wave(wave_file_meta, chunk_rows)
            indexed_files += len(wave_file_meta)
            indexed_chunks += len(chunk_rows)
    else:
        url = (
            f"https://{args.location}-aiplatform.googleapis.com/v1/projects/{args.project}"
            f"/locations/{args.location}/publishers/google/models/{args.model}:predict"
        )
        token_provider = TokenProvider()
        # Pre-fetch token once before spinning up threads
        token_provider.get()

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for w_start in range(0, len(pending_files), wave_size):
                wave = pending_files[w_start: w_start + wave_size]
                wave_file_meta = []
                wave_chunks = []
                for root_name, rel, rec, dates in wave:
                    sha, line_count, chunks = chunk_file(args.corpus_root, root_name, rel, rec, dates)
                    wave_file_meta.append((rel, root_name, sha, line_count, len(chunks)))
                    wave_chunks.extend(chunks)

                batches = build_batches(wave_chunks, args.batch_size)
                future_map = {
                    pool.submit(
                        embed_batch,
                        [c["embed_text"] for c in batch],
                        token_provider,
                        url,
                        args.dim,
                        "RETRIEVAL_DOCUMENT",
                        args.dtype,
                    ): idx
                    for idx, batch in enumerate(batches)
                }
                batch_results = [None] * len(batches)
                for fut in concurrent.futures.as_completed(future_map):
                    idx = future_map[fut]
                    batch_results[idx] = fut.result()

                chunk_rows = []
                for batch, (blobs, toks) in zip(batches, batch_results):
                    total_tokens += toks
                    for item, blob in zip(batch, blobs):
                        chunk_rows.append(
                            (
                                item["path"],
                                item["root"],
                                item["start_line"],
                                item["end_line"],
                                item["heading"],
                                item["source_class"],
                                item["doc_date"],
                                item["sha256"],
                                item["preview"],
                                blob,
                            )
                        )

                write_wave(wave_file_meta, chunk_rows)
                indexed_files += len(wave_file_meta)
                indexed_chunks += len(chunk_rows)
                elapsed = time.monotonic() - t0
                est_cost = (total_tokens / 1_000_000.0) * COST_PER_MILLION_TOKENS
                print(
                    f"  wave {indexed_files}/{len(pending_files)} files | +{len(chunk_rows)} chunks "
                    f"(total {indexed_chunks}) | {total_tokens:,} tokens | ${est_cost:.4f} | {elapsed:.1f}s",
                    flush=True,
                )

    total_chunks_db = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    total_files_db = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
    conn.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('updated_at', ?)", (
        datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    ))
    conn.commit()
    conn.close()

    elapsed = time.monotonic() - t0
    est_cost = (total_tokens / 1_000_000.0) * COST_PER_MILLION_TOKENS
    db_mb = args.db.stat().st_size / (1024 * 1024) if args.db.exists() else 0.0
    if args.chunks_only:
        print(
            f"build_embeddings: chunks-only indexed {indexed_files} files ({indexed_chunks} zero-vector chunks, "
            f"dtype={args.dtype}), skipped {skipped_files}, deleted {deleted_count} | "
            f"DB totals: {total_files_db} files, {total_chunks_db} chunks ({db_mb:.1f} MB) | "
            f"elapsed: {elapsed:.1f}s"
        )
    else:
        print(
            f"build_embeddings: indexed {indexed_files} files ({indexed_chunks} chunks, dtype={args.dtype}), "
            f"skipped {skipped_files}, deleted {deleted_count} | "
            f"DB totals: {total_files_db} files, {total_chunks_db} chunks ({db_mb:.1f} MB) | "
            f"tokens: {total_tokens:,} | est cost: ${est_cost:.4f} USD | elapsed: {elapsed:.1f}s"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
