"""Search the corpus offline with Python: ranked path:a-b with heading context, from every root.

  python3 -I -B tools/find.py <words...> [--max N] [--root NAME] [--scan] [--hybrid] [--vector-db PATH] [--vector-backend sqlite|pg] [--pg-container NAME] [--pg-db NAME] [--project ID] [--no-cache]

--no-cache is reserved in PR 1 for bypassing PR 2's PG query embedding cache (no-op on v1;
in-process RAM ADC token caching remains active).

--root names the root searched: palantir, anthropic, docs, theory, youtube or all (the default, with or
without --hybrid). The checklist of anthropic/ is built the same way from its records.

Default (without --hybrid) is 100% offline: no socket, no process, no index built. With --hybrid, combines
lexical search with Vertex AI gemini-embedding-001 semantic search over a local SQLite vector DB via
Reciprocal Rank Fusion (1 / (60 + rank)), while preserving every conflict, announced, published,
alias, source-class, and answer checklist guarantee of palantir/START.md.

The default call (find()): each argument is a term, lower-cased; a single word of STOPWORDS is dropped;
an argument that holds white space (quoted in the shell) is a phrase, its words in order with only
white space between them, and counts as one term. A term matches case-insensitively where it begins
a word ("limit" finds "limits"). Terms are expanded through the aliases.jsonl of palantir/ (and
anthropic/) when that file exists: a term equal to an alias's old or new name also finds the other
name. The unit of ranking is a section: from a heading (or the first searched line) to the next
heading, a section with only its heading joined to the next, one over 40 lines cut into pieces of at
most 40 lines. A section that holds at least one term is a hit (OR). Hits are ranked by BM25 (k1 1.2,
b 0.75; a unit's length its words; document frequency and average length over every section read by
the call), plus the term's weight times TITLE_BOOST for a term in the file's title and HEAD_BOOST for
one in the section's heading path; equal scores by class (documentation and docs, then writing and
synthesis, then theory notes, then talks and transcripts), then path, then line.

Searched without --root: palantir, anthropic, docs, theory and youtube. palantir: palantir/docs/** (an API
endpoint page under docs/<product>/api/ only above its last line "Content as served (<kind>), as JSON:
<raw path>", R57, or above an inline "## Content as served" JSON body), palantir/writing/** and the
"## Transcript" section of each palantir/talks/<event>/*.md. Left out: raw/, index/, maps/, every
README.md and INDEX.md of talks/, each copy whose manifest record holds same_as (cite the copy it
names), and each copy whose record holds publisher_state "removed" (its publisher removed it; it stays
in the manifest, R61), with the conflict values and alias records on it. anthropic: anthropic/writing/**
under the same rules. docs: every docs/**/*.md. theory: every theory/**/*.md but README.md (class
"theory note", specs/theory.md). youtube: every youtube/**/*.md but README.md and INDEX.md. No front
matter is searched.

One block a hit, ranked as above. At most PER_FILE hits a file and --max hits (default 20) are shown, and at most 20,480 bytes:

  <path>:<a>-<b> · <n> lines · <class> · <copy date or talk date> · <heading path>
    <line>: <the matching line>
      <note>                 (at most NOTES a hit)

<a>-<b> is the unit ranked (its blank first and last lines left out), at most 40 lines; the line shown
is its first with the most terms, a line that is no heading before a heading; <n> the number of lines
of the file. With --hybrid, the lexical part keeps the window rule of search_file() (every word within
WINDOW lines or in the heading path) and its section of at most 40 lines around the match. The notes put the facts of
the registries next to the hit (specs/palantir.md R54):

  conflict <id>: ...       a record of palantir/index/conflicts.jsonl with a value on the hit's lines
                           (or, but in an announcements or release-notes copy, on its file): the
                           fact, the current value and why, and every passage with its date and value
  announced: <path:a-b> (<date>, newest|oldest) <heading>
                           the newest and the oldest entry of an announcements or release-notes copy
                           of the product that links to the hit's page (a documentation hit that is
                           no such copy), with "+<k> more in <changes maps>"
  published: <date> ...    for a hit inside an announcements or release-notes copy, its entry's date
  also known as: <new> (formerly <old>): <path:a-b>
                           an alias record whose old or new name (of two words or more) is in the
                           hit's heading path or matching line

Before the hits, a "registry:" block (one a root with records) names once the conflicts whose text
holds every term and the aliases one of whose names holds them (or is in the words). After them, an "answer checklist:" of at
most CHECKLIST_LINES lines, built only from what the output showed, says what the answer must hold (the
answer form of palantir/START.md): a line a conflict named (both values, the current one, both
passages, the other out of date), the newest announced date, the classes of the hits when they are not
documentation alone, both names of an alias, and always the qualifiers line. Its head names the
START.md of the root searched (palantir's when the call reads it). Exit 0 with hits; 1 without ("no
hits for <words>; searched <n> files": no section of the files read holds a term); 2 on a usage error.
Builds no index; Python 3, standard library only.

The table of the served release (specs/corpus.md R41): when the served release's recipe holds `context`
and its index.sqlite holds the FTS5 table chunk_fts of tools/build_fts.py, the default call (without
--scan) ranks the rows of that table instead, read with mode=ro&immutable=1 and no corpus file read for
ranking: the same terms (aliases expanded), each alternative one quoted FTS5 string, ORed; FTS5 bm25
with the weights heading 2.0, body 1.0, context 1.0, questions 1.0 (FTS_WEIGHTS); equal scores by class,
then path and line; then the first RERANK_POOL reordered with the vectors of the index, no question embedded
(rerank()); rows under the roots named, a copy the search leaves out not read; a row whose
sha256 is not the working file's dropped as stale, a withdrawn path dropped, both counted on the release
line. A hit's range is the chunk's stored range (not cut to 40 lines), its heading path the chunk's
heading, its line the range's first holding a term (else its first non-empty line). The output is the
form above; after the release line a line `search: fts` (or `search: scan` for the file scan) names the
path taken. With --scan, a release without context or an index without chunk_fts, the file scan above.
A file that the table does not hold as it stands (no row, or a digest that is not its line of SHA256SUMS) is
scanned in the same call: up to NEWER_SHOWN of these files follow the ranked hits, and a line `newer: ...` says
so. --rows-only leaves this scan out: tools/eval_retrieval.py judges a release by its own rows.
"""
import array
import bisect
import datetime
import heapq
import hashlib
import json
import math
import os
import pathlib
import posixpath
import re
import shlex
import sqlite3
import struct
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROOTS = {"palantir": ("docs", "writing", "talks"), "anthropic": ("writing",)}
LIMIT = 20480
DEFAULT_MAX = 20
FULL_HITS = 3
ROW_HITS = 5
FULL_LINES = 60
PER_FILE = 3
WINDOW = 3
SPAN = 40
LINE_SHOWN = 300
NOTES = 4
CONFLICTS_A_HIT = 2
REGISTRY_EACH = 3
CHECKLIST_LINES = 12
CHECKLIST_SHOWN = 400
DOC_LABELS = ("documentation", "announcement", "release note")
LABELS = DOC_LABELS + ("writing", "community", "talk transcript")
QUALIFIERS = ("re-read each cited range: copy every qualifier (scope, exception, limit type, 'only', 'except',"
              " 'not') into the answer")
TEXT_SHOWN = 160
MAPS_SHOWN = 3
PUBLISHED = re.compile(r"Date published:[\s*_]*([0-9]{4}-[0-9]{2}-[0-9]{2})")
RELEASE_DATE = re.compile(r"- Date: ([A-Z][a-z]+) ([0-9]{1,2}), ([0-9]{4})(?=\s|\||\Z)")
MONTHS = {name: i for i, name in enumerate(
    ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
     "November", "December"), 1)}
LINK = re.compile(r"\]\(\s*<?([^()\s<>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")
MONTH_FILE = re.compile(r"/([0-9]{4}-[0-9]{2})\.md\Z")
RULE_LINES = ("", "***", "---", "* * *", "___")
API_BODY = re.compile(r"\n(?:## Content as served|Content as served \([^)\n]*\), as JSON: )")
HEADING = re.compile(r"(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*\Z")
FENCE = re.compile(r" {0,3}(\x60{3,}|~{3,})")
CLASS_RANK = {"documentation": 0, "docs": 0, "writing": 1, "community": 1, "synthesis": 1,
              "theory note": 2, "talk transcript": 3, "transcript": 3}
CLASS_LAST = 4      # a class CLASS_RANK does not know
HYBRID_ROOTS = ("palantir", "anthropic", "docs", "theory", "youtube", "github", "philschmid")
PLAIN_SUBDIRS = {"github": ("docs",), "philschmid": ("writing",)}
NOT_SEARCHED = {"theory": ("README.md",), "youtube": ("README.md", "INDEX.md")}     # catalogs, by root
HYBRID_ROOT_CHOICES = HYBRID_ROOTS + ("all",)
HYBRID_EXTRA_LABELS = ("synthesis", "docs", "theory note", "transcript")
DEFAULT_VECTOR_DB = "/var/lib/agent-platform/corpus-vectors.sqlite"
DEFAULT_VECTOR_BACKEND = "sqlite"
DEFAULT_PG_CONTAINER = "ap-pg"
DEFAULT_PG_DB = "corpus"
DEFAULT_PG_EF_SEARCH = 100
_PG_PSQL_OPTS = ("-v", "ON_ERROR_STOP=1", "-AtqX", "-F", "\t")
DEFAULT_VECTOR_WARN_CHUNKS = 150_000
DEFAULT_VECTOR_WARN_MS = 800.0
DEFAULT_PROJECT = (os.environ.get("VERTEX_PROJECT") or os.environ.get("GOOGLE_CLOUD_PROJECT")
                   or "project-7a7ef156-6ea9-43dd-a46")
DEFAULT_LOCATION = "us-central1"
DEFAULT_EMBED_MODEL = "gemini-embedding-001"
DEFAULT_EMBED_DIM = 768
RRF_K = 60
HYBRID_STOPWORDS = frozenset({
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do", "does", "for", "from",
    "has", "have", "how", "in", "into", "is", "it", "not", "of", "on", "or", "that", "the", "this",
    "to", "was", "were", "what", "when", "where", "which", "who", "why", "with",
})
OFFLINE_ROOTS = HYBRID_ROOTS
STOPWORDS = frozenset((
    "a an the and or but nor so yet of to in on at by for from with without into onto over under about after"
    " before between during through while as is are was were be been being am do does did done doing have"
    " has had having it its this that these those there their they them he she his her we our us you your i"
    " me my what which who whom whose when where why how if then than can could should would will shall may"
    " might must not no also just very more most some any each every").split())
BM25_K1 = 1.2
BM25_B = 0.75
TITLE_BOOST = 1.0
HEAD_BOOST = 0.5
WORD_CHARS = frozenset("0123456789abcdefghijklmnopqrstuvwxyz")
MARK = re.compile(r"^(?: {0,3}(?:\x60{3}|~{3})|#)", re.M)
ADC_ROOT_PATH = pathlib.Path("/root/.config/gcloud/application_default_credentials.json")
YT_DATE = re.compile(r"/([0-9]{4}-[0-9]{2}-[0-9]{2})-[^/]+\.md\Z")
USAGE = ("usage: python3 -I -B tools/find.py <words...> [--max N]"
         " [--root palantir|anthropic|docs|theory|youtube|github|philschmid|all] [--family ID]"
         " [--rows] [--scan] [--hybrid]"
         " [--vector-db PATH] [--vector-backend sqlite|pg] [--pg-container NAME]"
         " [--pg-db NAME] [--pg-schema auto|1|2] [--release-id ID]"
         " [--project ID] [--releases DIR] [--expired-ok] [--no-cache]\n")


def use(name):
    """Bind the paths of this module to the root of that name (one of ROOTS)."""
    p = name + "/"
    globals().update(
        ROOT_NAME=name, P=p, MANIFEST=p + "index/manifest.jsonl", SOURCES_INDEX=p + "index/sources.jsonl",
        ALIASES=p + "index/aliases.jsonl", CONFLICTS=p + "index/conflicts.jsonl", CHANGES_MAPS=p + "maps/changes/",
        SEARCHED=ROOTS[name],
        CHANGE_COPY=re.compile(re.escape(p) + r"docs/[^/]+/(?:announcements|release-notes)/[^/]+\.md\Z"))


use("palantir")


class UsageError(Exception):
    pass


VALID_FAMILY_ROOTS = HYBRID_ROOT_CHOICES


def _load_decision_families(corpus_root=ROOT):
    """Load index/decision-families.yaml using Python stdlib only."""
    path = pathlib.Path(corpus_root) / "index" / "decision-families.yaml"
    if not path.is_file():
        raise UsageError(f"decision families registry missing: {path}")
    families = {}
    current = None
    in_families = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped == "families:":
            in_families = True
            continue
        if not in_families:
            raise UsageError("invalid decision-families.yaml header")
        if raw.startswith("  - "):
            if current is not None and current.get("id"):
                families[current["id"]] = current
            current = {}
            rest = raw[4:].strip()
            if rest and ":" in rest:
                k, v = rest.split(":", 1)
                v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"):
                    v = v[1:-1]
                current[k.strip()] = v
        elif raw.startswith("    ") and current is not None and ":" in stripped:
            k, v = stripped.split(":", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"):
                v = v[1:-1]
            current[k.strip()] = v
    if current is not None and current.get("id"):
        families[current["id"]] = current
    for fid, fam in families.items():
        fam_root = fam.get("root")
        if fam_root not in VALID_FAMILY_ROOTS:
            raise UsageError(
                f"invalid root {fam_root!r} for family {fid!r}; expected one of: {', '.join(VALID_FAMILY_ROOTS)}"
            )
    return families


def parse(argv, corpus_root=ROOT):
    """(terms, max, root, hybrid, vector_db, project, releases, expired_ok, explicit_db, scan,
    vector_backend, pg_container, pg_db, no_cache, pg_schema, release_id_opt): each term a list of its lower-case words."""
    terms, cap, root, hybrid = [], DEFAULT_MAX, None, False
    vector_db, project = DEFAULT_VECTOR_DB, DEFAULT_PROJECT
    releases, expired_ok, explicit_db, scan = None, False, False, False
    vector_backend, pg_container, pg_db = DEFAULT_VECTOR_BACKEND, DEFAULT_PG_CONTAINER, DEFAULT_PG_DB
    no_cache = False
    pg_schema, release_id_opt, family_id = "auto", None, None
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--expired-ok":
            expired_ok = True
        elif a == "--no-cache":
            no_cache = True
        elif a == "--releases" or a.startswith("--releases="):
            releases = a[11:] if a.startswith("--releases=") else (args.pop(0) if args else "")
            if not releases:
                raise UsageError("--releases requires a directory")
        elif a == "--hybrid":
            hybrid = True
        elif a == "--scan":
            scan = True
        elif a == "--root" or a.startswith("--root="):
            v = a[7:] if a.startswith("--root=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--root requires a root name")
            root = v
        elif a == "--max" or a.startswith("--max="):
            v = a[6:] if a.startswith("--max=") else (args.pop(0) if args else "")
            if not v.isdigit() or int(v) < 1:
                raise UsageError(f"--max wants a positive whole number, not {v!r}")
            cap = int(v)
        elif a == "--vector-db" or a.startswith("--vector-db="):
            v = a[12:] if a.startswith("--vector-db=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--vector-db requires a path")
            vector_db = v
            explicit_db = True
        elif a == "--vector-backend" or a.startswith("--vector-backend="):
            v = a[17:] if a.startswith("--vector-backend=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--vector-backend requires a backend name")
            vector_backend = v
        elif a == "--pg-container" or a.startswith("--pg-container="):
            v = a[15:] if a.startswith("--pg-container=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--pg-container requires a container name")
            pg_container = v
        elif a == "--pg-db" or a.startswith("--pg-db="):
            v = a[8:] if a.startswith("--pg-db=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--pg-db requires a database name")
            pg_db = v
        elif a == "--pg-schema" or a.startswith("--pg-schema="):
            v = a[12:] if a.startswith("--pg-schema=") else (args.pop(0) if args else "")
            if v not in ("auto", "1", "2"):
                raise UsageError(f"--pg-schema wants auto, 1 or 2, not {v!r}")
            pg_schema = v
        elif a == "--release-id" or a.startswith("--release-id="):
            v = a[13:] if a.startswith("--release-id=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--release-id requires a release id")
            release_id_opt = v
        elif a == "--family" or a.startswith("--family="):
            v = a[9:] if a.startswith("--family=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--family requires a family id")
            family_id = v
        elif a == "--project" or a.startswith("--project="):
            v = a[10:] if a.startswith("--project=") else (args.pop(0) if args else "")
            if not v:
                raise UsageError("--project requires a project id")
            project = v
        elif a.startswith("--"):
            raise UsageError(f"unknown option {a}")
        else:
            words = a.replace('"', " ").split()
            if words:
                terms.append([w.lower() for w in words])
    if family_id is not None:
        families = _load_decision_families(corpus_root)
        fam = families.get(family_id)
        if fam is None:
            known = ", ".join(sorted(families))
            raise UsageError(f"unknown --family {family_id!r}; expected one of: {known}")
        if root is None and fam.get("root"):
            root = fam["root"]
        if not terms and fam.get("seed_query"):
            for w in fam["seed_query"].replace('"', " ").split():
                terms.append([w.lower()])
    if not terms:
        raise UsageError("no words to search for")
    if vector_backend not in VECTOR_BACKENDS:
        raise UsageError(
            f"--vector-backend wants one of {', '.join(sorted(VECTOR_BACKENDS))}, not {vector_backend!r}"
        )
    if scan and hybrid:
        raise UsageError("--scan is the offline call's file scan; it is not read with --hybrid")
    if vector_backend != DEFAULT_VECTOR_BACKEND and not hybrid:
        raise UsageError(f"--vector-backend {vector_backend} requires --hybrid")
    if (pg_schema != "auto" or release_id_opt is not None) and (not hybrid or vector_backend != "pg"):
        raise UsageError("--pg-schema and --release-id require --hybrid --vector-backend pg")
    if release_id_opt is not None and not _RELEASE_ID.fullmatch(release_id_opt):
        raise UsageError(f"--release-id wants 16 lowercase hex chars, not {release_id_opt!r}")
    root = root or "all"
    if root not in HYBRID_ROOT_CHOICES:
        raise UsageError(f"--root wants one of {', '.join(HYBRID_ROOT_CHOICES)}, not {root!r}")
    return (terms, cap, root, hybrid, vector_db, project, releases, expired_ok, explicit_db, scan,
            vector_backend, pg_container, pg_db, no_cache, pg_schema, release_id_opt)


def shown(terms):
    return " ".join(f'"{" ".join(t)}"' if len(t) > 1 else t[0] for t in terms)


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


def lines_ok(v):
    return (isinstance(v, list) and len(v) == 2 and all(type(x) is int for x in v) and 1 <= v[0] <= v[1])


def removed_paths(manifest):
    """The copies whose publisher removed them (R61): the search names none of their passages."""
    return {rel for rel, rec in (manifest or {}).items() if rec.get("publisher_state") == "removed"}


def alias_records(root, manifest=None):
    """The records of aliases.jsonl with two names, a path and lines; with the manifest, those on a copy
    its publisher removed left out (R61)."""
    gone = removed_paths(manifest)
    return [r for r in read_jsonl(root / ALIASES)
            if all(isinstance(r.get(k), str) and r[k].split() for k in ("old", "new", "path"))
            and lines_ok(r.get("lines")) and r["path"] not in gone]


def conflict_records(root, manifest=None):
    """The records of conflicts.jsonl with an id, a fact, a current value and values with passages; with
    the manifest, the values on a copy its publisher removed left out, and a record left with no value
    (R61)."""
    gone = removed_paths(manifest)
    out = []
    for r in read_jsonl(root / CONFLICTS):
        vals = r.get("values")
        if (all(isinstance(r.get(k), str) for k in ("id", "fact", "current")) and isinstance(vals, list)
                and vals and all(isinstance(v, dict) and isinstance(v.get("path"), str)
                                 and lines_ok(v.get("lines")) for v in vals)):
            if gone and any(v["path"] in gone for v in vals):
                r = dict(r, values=[v for v in vals if v["path"] not in gone])
                if not r["values"]:
                    continue
            out.append(r)
    return sorted(out, key=lambda r: r["id"].encode("utf-8"))


def aliases(recs):
    """Lower-case name -> the set of lower-case names it stands for (itself included)."""
    groups = {}
    for rec in recs:
        names = [" ".join(rec[k].lower().split()) for k in ("old", "new")]
        merged = set(names)
        for n in names:
            merged |= groups.get(n, set())
        for n in merged:
            groups[n] = merged
    return groups


def expand(terms, groups):
    """Each term as its sorted alternatives (each a list of words); the whole query as one term
    when the words together name an alias."""
    whole = " ".join(w for t in terms for w in t)
    if len(terms) > 1 and whole in groups:
        terms = [whole.split()]
    out = []
    for t in terms:
        names = groups.get(" ".join(t), {" ".join(t)})
        out.append(sorted(n.split() for n in names))
    return out


def pattern(alts):
    """One regex for a term: any alternative, beginning a word, white space between its words."""
    parts = [r"\s+".join(re.escape(w) for w in words) for words in alts]
    return re.compile(r"(?<![0-9A-Za-z])(?:" + "|".join(parts) + ")", re.IGNORECASE)


def records(root):
    """path -> manifest record; video URL -> date_published of sources.jsonl."""
    rec = {r["path"]: r for r in read_jsonl(root / MANIFEST) if isinstance(r.get("path"), str)}
    dates = {r["url"]: r["date_published"] for r in read_jsonl(root / SOURCES_INDEX)
             if isinstance(r.get("url"), str) and isinstance(r.get("date_published"), str)}
    return rec, dates


def left_out(rec):
    """A copy the search leaves out: same_as (cite the copy it names) or removed by its publisher (R61)."""
    return bool(rec.get("same_as")) or rec.get("publisher_state") == "removed"


def candidates(root, manifest):
    """The searched files, as paths from the corpus root, in byte order."""
    out = []
    for top in SEARCHED:
        base = root / P / top
        if not base.is_dir():
            continue
        for p in base.rglob("*.md"):
            rel = p.relative_to(root).as_posix()
            parts = rel[len(P):].split("/")
            if top == "talks" and (len(parts) == 2 or parts[-1] in ("README.md", "INDEX.md")):
                continue
            if left_out(manifest.get(rel, {})):
                continue
            if p.is_file():
                out.append(rel)
    return sorted(out, key=lambda s: s.encode("utf-8"))


def front_matter(lines):
    """(top-level key -> value, index of the first line after the front matter)."""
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
    """(paths, sects, heads): for each line index the heading path above it (a tuple of (level,
    text)) and the index of the line that begins its section; the (index, level) of each heading."""
    path, fence, sect = (), None, start
    paths, sects, heads = [], [], []
    for i in range(len(lines)):
        line = lines[i]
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
                    path = tuple(h for h in path if h[0] < level) + ((level, m.group(2)),)
                    sect = i
                    heads.append((i, level))
        paths.append(path)
        sects.append(sect)
    return paths, sects, heads


def region(rel, lines, start, paths, heads):
    """[first, end) of the searched lines of a file: a talk's "## Transcript" section, else the
    lines after the front matter."""
    if not rel.startswith(P + "talks/"):
        return start, len(lines)
    for k, (i, level) in enumerate(heads):
        if level == 2 and paths[i][-1] == (2, "Transcript"):
            end = next((j for j, lv in heads[k + 1:] if lv <= 2), len(lines))
            return i + 1, end
    return 0, 0


def section(i, lines, sects, heads, first, end):
    """[a, b] (0-based, inclusive) of the section that holds line i, at most SPAN lines."""
    a = max(sects[i], first)
    nxt = next((h for h, _ in heads if h > i), end)
    b = min(nxt, end) - 1
    while b > i and not lines[b].strip():
        b -= 1
    if b - a + 1 > SPAN:
        a = max(a, i - SPAN // 2)
        b = min(b, a + SPAN - 1)
        a = max(a, b - SPAN + 1)
    while a < i and not lines[a].strip():
        a += 1
    return a, b


def class_name(rel):
    if rel.startswith(P + "docs/"):
        return "documentation"
    if rel.startswith(P + "writing/community/"):
        return "community"
    if rel.startswith(P + "writing/") and ROOT_NAME == "anthropic":
        return "writing: " + rel[len(P + "writing/"):].rsplit("/", 1)[0]
    if rel.startswith(P + "writing/"):
        return "writing"
    return "talk transcript"


def date_of(rel, rec, fm, dates):
    if ROOT_NAME == "anthropic":
        d = dates.get(rec.get("source") or "")
        c = rec.get("copied") or fm.get("date_copied")
        return (f"published {d}" if d else "undated") + (f", copied {c}" if c else ", copy date not recorded")
    if rel.startswith(P + "talks/"):
        d = fm.get("date") or dates.get(rec.get("source") or fm.get("url") or "")
        event = fm.get("event") or rel.split("/")[2]
        return f"{event}, {d}" if d else f"{event}, date not recorded"
    d = rec.get("copied") or fm.get("date_copied")
    return f"copied {d}" if d else "copy date not recorded"


def clip(line, m):
    line = line.strip()
    if len(line) <= LINE_SHOWN:
        return line
    s = line.find(m) if m else -1
    a = max(0, min(s - LINE_SHOWN // 3, len(line) - LINE_SHOWN)) if s >= 0 else 0
    return ("…" if a else "") + line[a:a + LINE_SHOWN] + ("…" if a + LINE_SHOWN < len(line) else "")


def search_file(root, rel, rec, dates, regs, needles):
    data = (root / rel).read_bytes()
    text = data.decode("utf-8", errors="replace")
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    low = text.lower()
    if not all(any(n in low for n in ns) for ns in needles):
        return []
    if "/api/" in rel:
        cut = API_BODY.search(text)
        if cut:
            text = text[:cut.start()]
    lines = text.split("\n")
    fm, start = front_matter(lines)
    paths, sects, heads = outline(lines, start)
    first, end = region(rel, lines, start, paths, heads)
    where = [[i for i in range(first, end) if r.search(lines[i])] for r in regs]
    title = rec.get("title") or fm.get("title") or ""
    in_title = sum(1 for r in regs if r.search(title))
    hits = {}
    for i in sorted(set(j for w in where for j in w)):
        head = " › ".join(h for _, h in paths[i])
        in_head = [bool(r.search(head)) for r in regs]
        near = [any(abs(j - i) <= WINDOW for j in w) for w in where]
        if not all(n or h for n, h in zip(near, in_head)):
            continue
        a, b = section(i, lines, sects, heads, first, end)
        on_line = sum(1 for r in regs if r.search(lines[i]))
        key = (rel, a)
        if key in hits and hits[key]["on_line"] >= on_line:
            continue
        occ = sum(len(r.findall(lines[j])) for r in regs for j in range(a, b + 1))
        hits[key] = {"rel": rel, "a": a, "b": b, "i": i, "on_line": on_line, "title": in_title,
                     "head": sum(in_head), "density": round(occ / max(b - a + 1, 5), 1),
                     "cls": class_name(rel), "date": date_of(rel, rec, fm, dates), "count": count,
                     "source": rec.get("source"),
                     "path": head or title or "(no heading)",
                     "line": clip(lines[i], next((m.group(0) for r in regs
                                                  for m in [r.search(lines[i])] if m), ""))}
    return list(hits.values())


def rank(h):
    return (-h["title"], -h["head"], -h["density"], CLASS_RANK[h["cls"].split(":")[0]], h["rel"].encode("utf-8"), h["i"])


def hit_header(h):
    suffix = ""
    if h.get("rrf") is not None:
        parts = [f"rrf={h['rrf']:.4f}"]
        if h.get("lex_rank") is not None:
            parts.append(f"lex=#{h['lex_rank']}")
        if h.get("sem_rank") is not None:
            parts.append(f"sem=#{h['sem_rank']}")
        if h.get("sem_score") is not None:
            parts.append(f"cos={h['sem_score']:.3f}")
        suffix = f" [hybrid {' '.join(parts)}]"
    return (f"{h['rel']}:{h['a'] + 1}-{h['b'] + 1} · {h['count']} lines · {h['cls']} · {h['date']}"
            f" · {h['path']}{suffix}\n")


def block(h, notes=()):
    return hit_header(h) + f"  {h['i'] + 1}: {h['line']}\n" + "".join(f"    {n}\n" for n in notes)


def hit_text_lines(root, h):
    """Exact lines of h's range [a, b] (0-based inclusive), split on LF only (matching sed -n 'a,bp')."""
    data = (root / h["rel"]).read_bytes()
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    lines = data.decode("utf-8", errors="replace").split("\n")
    a = max(0, h["a"])
    b = min(h["b"], count - 1) if count else -1
    if b < a:
        return [], 0
    end = min(b, a + FULL_LINES - 1)
    return [(j + 1, lines[j].rstrip("\r")) for j in range(a, end + 1)], max(0, b - end)


def full_block(h, text_lines, more, notes=()):
    body = "".join(f"  {ln}: {txt}\n" for ln, txt in text_lines)
    if more:
        body += f"  ... {more} more lines ({h['rel']}:{text_lines[-1][0] + 1}-{h['b'] + 1})\n"
    return hit_header(h) + body + "".join(f"    {n}\n" for n in notes)


# ---- notes: the registries and the changes next to each hit ---------------------------------------

def short(text, n=TEXT_SHOWN):
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[:n - 1].rstrip() + "…"


def ref(path, lines):
    return f"{path}:{lines[0]}-{lines[1]}"


def norm_key(s):
    s = s.rstrip("/")
    for ext in (".md", ".html"):
        if s.endswith(ext):
            s = s[:-len(ext)]
    return s


def url_keys(url):
    """A web URL as its keys: host and path, and the path alone."""
    u = urllib.parse.urlsplit(url)
    host = u.netloc.lower()
    host = host[4:] if host.startswith("www.") else host
    return {norm_key(host + u.path), norm_key(u.path)} - {""}


def link_keys(rel, target):
    """The keys of a link target in the copy rel: a web URL, a site path (also read as a path under
    palantir/docs/), or a path relative to the copy."""
    t = target.split("#", 1)[0].split("?", 1)[0]
    if not t:
        return set()
    if SCHEME.match(t):
        return url_keys(t) if t.lower().startswith(("http://", "https://")) else set()
    if t.startswith("/"):
        return {norm_key(t), norm_key(P + "docs" + t)}
    return {norm_key(posixpath.normpath(posixpath.join(posixpath.dirname(rel), t)))}


def page_keys(rel, source):
    """The keys of a documentation copy: its path, and its source URL with and without the host."""
    keys = {norm_key(rel)}
    if isinstance(source, str) and source.lower().startswith(("http://", "https://")):
        keys |= url_keys(source)
    return keys


def is_change_copy(rel):
    return bool(CHANGE_COPY.match(rel))


def change_entries(rel, text):
    """The dated entries of an announcements or release-notes copy, each {rel, a, b (0-based,
    inclusive), date, month (of its changes map), head}: a release note is a level-2 heading whose next
    line that is not blank is "- Date: <Month> <D>, <YYYY>"; an announcement a level-2 section with its
    "Date published", else each part of it (the lead, then each level-3 section) dated by the month of
    a copy named <YYYY-MM>.md."""
    lines = text.split("\n")
    _, start = front_matter(lines)
    paths, _, heads = outline(lines, start)
    n = len(lines)

    def entry(a, b, date, month):
        while b > a and lines[b].strip() in RULE_LINES:
            b -= 1
        head = " › ".join(h for lv, h in paths[a] if lv >= 2)
        return {"rel": rel, "a": a, "b": b, "date": date, "month": month, "head": head}

    out = []
    if "/release-notes/" in rel:
        starts = []
        for i, level in heads:
            if level != 2:
                continue
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            m = RELEASE_DATE.match(lines[j].strip()) if j < n else None
            if not m or m.group(1) not in MONTHS:
                continue
            try:
                date = datetime.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2))).isoformat()
            except ValueError:
                continue
            starts.append((i, date))
        for k, (i, date) in enumerate(starts):
            end = starts[k + 1][0] - 1 if k + 1 < len(starts) else n - 1
            out.append(entry(i, end, date, date[:7]))
        return out
    m = MONTH_FILE.search(rel)
    month = m.group(1) if m else None
    h2 = [i for i, level in heads if level == 2]
    for k, i in enumerate(h2):
        end = h2[k + 1] - 1 if k + 1 < len(h2) else n - 1
        date = next((p.group(1) for j in range(i, end + 1) for p in [PUBLISHED.search(lines[j])] if p), None)
        if date:
            out.append(entry(i, end, date, month or date[:7]))
        elif month:
            h3 = [j for j, level in heads if level == 3 and i < j <= end]
            cuts = [i] + h3 + [end + 1]
            for a, b in zip(cuts, cuts[1:]):
                if b - 1 >= a:
                    out.append(entry(a, b - 1, month, month))
    return out


class Changes:
    """The entries of the announcements and release-notes copies (same_as copies left out), and the
    entries that link to each key, read once and only when a note needs them."""

    def __init__(self, root, manifest):
        self.root, self.manifest, self.by_rel, self.by_key = root, manifest, None, None

    def load(self):
        if self.by_rel is not None:
            return
        self.by_rel, self.by_key = {}, {}
        docs = self.root / P / "docs"
        found = []
        for kind in ("announcements", "release-notes"):
            found += docs.glob(f"*/{kind}/*.md") if docs.is_dir() else []
        rels = sorted({p.relative_to(self.root).as_posix() for p in found if p.is_file()},
                      key=lambda s: s.encode("utf-8"))
        for rel in rels:
            if left_out(self.manifest.get(rel, {})):
                continue
            text = (self.root / rel).read_bytes().decode("utf-8", errors="replace")
            lines = text.split("\n")
            entries = change_entries(rel, text)
            self.by_rel[rel] = entries
            for e in entries:
                for j in range(e["a"], e["b"] + 1):
                    if "](" not in lines[j]:
                        continue
                    for m in LINK.finditer(lines[j]):
                        for key in link_keys(rel, m.group(1)):
                            got = self.by_key.setdefault(key, [])
                            if not got or got[-1][0] is not e:
                                got.append((e, j))

    def entry_of(self, rel, i):
        self.load()
        return next((e for e in self.by_rel.get(rel, []) if e["a"] <= i <= e["b"]), None)

    def linking(self, rel, source):
        """(entry, line of its first link) of each entry that links to the page, oldest first; at
        one date an announcement before a release note."""
        self.load()
        seen = {}
        for key in page_keys(rel, source):
            for e, j in self.by_key.get(key, []):
                k = (e["rel"], e["a"])
                seen[k] = (e, min(j, seen[k][1])) if k in seen else (e, j)
        return sorted(seen.values(), key=lambda ej: (ej[0]["date"], "/release-notes/" in ej[0]["rel"],
                                                     ej[0]["rel"].encode("utf-8"), ej[0]["a"]))


def entry_text(e, j=None):
    """path:a-b of an entry; of the lines around its link j when the entry is longer than SPAN."""
    a, b = e["a"], e["b"]
    if j is not None and b - a + 1 > SPAN:
        a, b = max(a, j - WINDOW), min(b, j + WINDOW)
    return f"{e['rel']}:{a + 1}-{b + 1}"


def change_notes(h, changes, pages, facts=None):
    """published: for a hit inside a changes copy; announced: the newest and the oldest entry that
    link to a documentation hit's page (in full at the first hit of the page, then "as above").
    facts, when given, gets ("published", entry, date) and ("announced", page, newest entry, its date,
    oldest entry, its date) for the answer checklist."""
    facts = [] if facts is None else facts
    if h["cls"] != "documentation":
        return []
    if is_change_copy(h["rel"]):
        e = changes.entry_of(h["rel"], h["i"])
        if e:
            facts.append(("published", entry_text(e), e["date"]))
        return [f"published: {e['date']} (entry {entry_text(e)}: {short(e['head'], 120)})"] if e else []
    ents = changes.linking(h["rel"], h.get("source"))
    if not ents:
        return []
    if h["rel"] in pages:
        if len(ents) == 1:
            return [f"announced: as above for this page (1 entry, {ents[0][0]['date']})"]
        return [f"announced: as above for this page ({len(ents)} entries, newest {ents[-1][0]['date']},"
                f" oldest {ents[0][0]['date']})"]
    pages.add(h["rel"])
    (new, jn) = next(ej for ej in ents if ej[0]["date"] == ents[-1][0]["date"])
    (old, jo) = ents[0]
    facts.append(("announced", h["rel"], entry_text(new, jn), new["date"], entry_text(old, jo), old["date"]))
    if new is old:
        out = [f"announced: {entry_text(new, jn)} ({new['date']}) {short(new['head'], 120)}"]
    else:
        out = [f"announced: {entry_text(new, jn)} ({new['date']}, newest) {short(new['head'], 120)}",
               f"announced: {entry_text(old, jo)} ({old['date']}, oldest) {short(old['head'], 120)}"]
    rest = [ej for ej in ents if ej[0] is not new and ej[0] is not old]
    if rest:
        months = sorted({e["month"] for e, _ in rest}, reverse=True)
        maps = ", ".join(f"{CHANGES_MAPS}{m}.md" for m in months[:MAPS_SHOWN])
        left = len(months) - MAPS_SHOWN
        more = f" and {left} more month{'s' if left > 1 else ''}" if left > 0 else ""
        out[-1] += f" · +{len(rest)} more in {maps}{more}"
    return out


def overlaps(v, rel, a, b):
    """True when a conflict value is on rel and its lines overlap [a, b] (1-based)."""
    return v["path"] == rel and v["lines"][0] <= b and a <= v["lines"][1]


def conflict_full(c, rel=None, a=0, b=0):
    vals = []
    for v in c["values"]:
        mark = " [this hit]" if overlaps(v, rel, a, b) else ""
        vals.append(f"{ref(v['path'], v['lines'])} ({v.get('date') or 'undated'}) \"{short(v.get('value', ''), 100)}\"{mark}")
    why = f" Why: {short(c['why'], 400)}" if isinstance(c.get("why"), str) else ""
    return (f"conflict {c['id']}: {short(c['fact'])} Current: {short(c['current'])}.{why}"
            f" Passages: " + "; ".join(vals))


def conflict_short(c, rel, a, b):
    own = ([v for v in c["values"] if overlaps(v, rel, a, b)]
           or [v for v in c["values"] if v["path"] == rel])
    says = f"this {'passage' if overlaps(own[0], rel, a, b) else 'page'} says \"{short(own[0].get('value', ''), 100)}\"; " if own else ""
    return f"conflict {c['id']} (in full above): {says}current: {short(c['current'])}"


def conflict_text(c):
    return " ".join([c["fact"], c["current"]] + [str(v.get("value", "")) for v in c["values"]])


def conflict_notes(h, confs, shown, regs, room, facts=None):
    """The conflicts with a value on the hit's lines, then (but in a changes copy) on its file, those
    whose text holds more of the words first; facts, when given, gets ("conflict", id) of each."""
    facts = [] if facts is None else facts
    rel, a, b = h["rel"], h["a"] + 1, h["b"] + 1
    near = [c for c in confs if any(overlaps(v, rel, a, b) for v in c["values"])]
    far = [] if is_change_copy(rel) else [c for c in confs if c not in near
                                            and any(v["path"] == rel for v in c["values"])]
    far.sort(key=lambda c: -sum(1 for r in regs if r.search(conflict_text(c))))
    out = []
    for c in (near + far)[:room]:
        out.append(conflict_short(c, rel, a, b) if c["id"] in shown else conflict_full(c, rel, a, b))
        shown.add(c["id"])
        facts.append(("conflict", c["id"]))
    left = len(near + far) - len(out)
    if out and left > 0:
        out[-1] += f" (+{left} more conflict{'s' if left > 1 else ''} on this page: {P}START.md, Known conflicts)"
    return out


def name_pattern(name):
    """A name of an alias, beginning and ending a word, white space between its words, any case."""
    body = r"\s+".join(re.escape(w) for w in name.split())
    return re.compile(r"(?<![0-9A-Za-z])" + body + r"(?![0-9A-Za-z])", re.IGNORECASE)


def notable(name):
    """A name a note looks for: two words or more, or one that holds more than letters (".in_")."""
    return len(name.split()) > 1 or not name.isalpha()


class Aliases:
    """The alias records grouped by new name: each new name with its earlier names and passages."""

    def __init__(self, recs):
        groups = {}
        for r in recs:
            groups.setdefault(r["new"], []).append(r)
        self.groups = sorted(groups.items(), key=lambda kv: (kv[0].lower(), kv[0]))
        self.pats = []
        for new, rs in self.groups:
            for name in sorted({new} | {r["old"] for r in rs}):
                if notable(name):
                    self.pats.append((name_pattern(name), new))

    @staticmethod
    def olds(rs):
        return " / ".join(sorted({r["old"] for r in rs}, key=lambda s: (s.lower(), s)))

    @staticmethod
    def passages(rs, k=2):
        rs = sorted(rs, key=lambda r: (r["path"].encode("utf-8"), r["lines"]))
        more = f" +{len(rs) - k} more" if len(rs) > k else ""
        return ", ".join(ref(r["path"], r["lines"]) for r in rs[:k]) + more

    def item(self, new, shown, k=1):
        rs = dict(self.groups)[new]
        if new in shown:
            return f"{new} (formerly {self.olds(rs)})"
        shown.add(new)
        return f"{new} (formerly {self.olds(rs)}; {self.passages(rs, k)})"

    def notes(self, h, shown, facts=None):
        """The new names one of whose names is in the heading path or the matching line (a name inside
        a longer name found there left out); facts, when given, gets ("alias", new) of each shown."""
        facts = [] if facts is None else facts
        text = h["path"] + "\n" + h["line"]
        spans = [(m.start(), m.end(), new) for pat, new in self.pats for m in pat.finditer(text)]
        keep = sorted({new for a, b, new in spans
                       if not any(a2 <= a and b <= b2 and (b2 - a2) > (b - a) for a2, b2, _ in spans)},
                      key=lambda s: (s.lower(), s))
        if not keep:
            return []
        more = f" · +{len(keep) - 2} more: {P}maps/aliases.md" if len(keep) > 2 else ""
        facts.extend(("alias", n) for n in keep[:2])
        return ["also known as: " + " · ".join(self.item(n, shown) for n in keep[:2]) + more]


def registry(terms, regs, confs, al):
    """The registry block: conflicts whose fact, current value or values hold every word; alias pairs
    one of whose names holds every word, or is a phrase of the words."""
    query = " " + " ".join(w for t in terms for w in t) + " "
    lines, shown, shown_names, facts = [], set(), set(), []
    cs = [c for c in confs if all(r.search(conflict_text(c)) for r in regs)]
    for c in cs[:REGISTRY_EACH]:
        lines.append(conflict_full(c))
        shown.add(c["id"])
        facts.append(("conflict", c["id"]))
    names = []
    for new, rs in al.groups:
        if any(all(r.search(name) for r in regs)
               or (notable(name) and f" {' '.join(name.lower().split())} " in query)
               for name in {new} | {r["old"] for r in rs}):
            names.append(new)
    pairs = names
    for new in names[:REGISTRY_EACH]:
        lines.append("alias: " + al.item(new, shown_names, 2))
        facts.append(("alias", new))
    left = max(0, len(cs) - REGISTRY_EACH) + max(0, len(pairs) - REGISTRY_EACH)
    if left:
        lines.append(f"+{left} more: {P}START.md (Known conflicts) and {P}maps/aliases.md")
    if not lines:
        return "", shown, shown_names, facts
    return (f"registry: what {P}index/ records on these words (never cite it; cite the passages it"
            " names):\n" + "".join(f"  {x}\n" for x in lines)), shown, shown_names, facts


def notes_of(h, confs, changes, al, seen, regs):
    """At most NOTES lines: conflicts, then changes, then aliases; seen holds what is already in full
    above (conflict ids, pages, new names) and is updated."""
    chg_facts, ali_facts, conf_facts = [], [], []
    chg = change_notes(h, changes, seen["pages"], chg_facts)
    ali = al.notes(h, seen["names"], ali_facts)
    room = max(1, min(CONFLICTS_A_HIT, NOTES - len(chg) - len(ali)))
    conf = conflict_notes(h, confs, seen["conflicts"], regs, room, conf_facts)
    notes = (conf + chg + ali)[:NOTES]
    kept = len(notes) - len(conf)
    # the facts of the notes printed (an alias note cut by the bound of NOTES is left out)
    seen["facts"].extend(conf_facts + chg_facts + (ali_facts if kept > len(chg) else []))
    return notes


# ---- the answer checklist: what the answer must say, from what this output showed --------------------

def label(h):
    """The class of a hit as the answer names it: an announcement and a release note apart."""
    if h["cls"] == "documentation" and is_change_copy(h["rel"]):
        return "announcement" if "/announcements/" in h["rel"] else "release note"
    return h["cls"]


def unique(items):
    out = []
    for x in items:
        if x not in out:
            out.append(x)
    return out


def checklist(facts, shown_hits, confs, al, extra_labels=(), normalize_writing=False,
              include_qualifiers=True):
    """The "answer checklist:" footer, at most CHECKLIST_LINES lines, from the facts of the registry
    block and of the notes printed and from the classes of the hits printed."""
    by_id = {c["id"]: c for c in confs}
    groups = dict(al.groups)
    tail = []
    ann = [f for f in facts if f[0] == "announced"]
    pub = [f for f in facts if f[0] == "published"]
    keep = "; if an older announcement or page says beta/preview/unsupported, name it as out of date"
    if ann:
        _, page, new, new_date, old, old_date = ann[0]
        oldest = f"; oldest {old} ({old_date})" if old != new else ""
        more = (f"; +{len(ann) - 1} more page{'s' if len(ann) > 2 else ''} with announced: notes above"
                if len(ann) > 1 else "")
        tail.append(f"give the date it became GA/available: {new} ({new_date}), newest announced for {page}"
                    f"{oldest}{keep}{more}")
    elif pub:
        _, entry, date = pub[0]
        tail.append(f"give the date it became GA/available: {entry} ({date}, published){keep}")

    def norm_label(h):
        lb = label(h)
        if normalize_writing and lb.startswith("writing:"):
            return "writing"
        return lb

    all_labels = LABELS + tuple(extra_labels)
    labels = [x for x in all_labels if any(norm_label(h) == x for h in shown_hits)]
    doc_set = DOC_LABELS if include_qualifiers else DOC_LABELS + ("docs",)
    docs = [x for x in labels if x in doc_set]
    if docs and len(docs) < len(labels):
        tail.append(f"classes here: {', '.join(labels)}: say which class each claim comes from; for a"
                    f" talk/writing/community-only claim also state what the docs say on it")
    elif labels == ["theory note"]:
        tail.append("classes here: theory note only: a model's text over one reference, not the work itself; cite"
                    " path:a-b as a reason for a choice, with the note's reference, never as proof of what the"
                    " work says")
    elif labels and not docs:
        tail.append(f"classes here: {', '.join(labels)} only, no documentation hit: say which class each"
                    f" claim comes from; search again with other or fewer words for what the docs say on it,"
                    f" and state it (or that the docs are silent)")
    names = [n for n in unique(f[1] for f in facts if f[0] == "alias") if n in groups]
    if names:
        more = f" · +{len(names) - 2} more above" if len(names) > 2 else ""
        tail.append("give both names: " + " · ".join(f"{n} (formerly {al.olds(groups[n])})" for n in names[:2])
                    + more)
    if include_qualifiers:
        tail.append(QUALIFIERS)
    ids = [i for i in unique(f[1] for f in facts if f[0] == "conflict") if i in by_id]
    if not include_qualifiers and not tail and not ids:
        return ""
    room = CHECKLIST_LINES - 1 - len(tail)
    lines = []
    for i in ids[:room]:
        dates = sorted({v.get("date") or "undated" for v in by_id[i]["values"]},
                       key=lambda d: (d == "undated", d))
        lines.append(f"conflict {i}: name both values, which is current ({short(by_id[i]['current'], 100)}),"
                     f" and cite both passages; call the other one out of date (passage dates: {', '.join(dates)})")
    if len(ids) > room:
        lines[-1] += f" (+{len(ids) - room} more conflicts above: the same for each)"
    body = [clip(x, "") if len(x) > CHECKLIST_SHOWN else x for x in lines + tail]
    return (f"answer checklist: the answer form of {P}START.md, from what this output showed:\n"
            + "".join(f"  - {x}\n" for x in body))


# ---- hybrid semantic search (Contextual Retrieval + RRF, preserving all START.md guarantees) -------

_ADC_REFRESH_MARGIN_SEC = 300.0
_ADC_FALLBACK_TTL_SEC = 600.0
_OAUTH2_TOKEN_URL = "https://oauth2.googleapis.com/token"
_TOKEN_LOCK = threading.Lock()
_TOKEN_CACHE = {"token": None, "expires_at_mono": 0.0}


def _clear_adc_token_cache():
    """Clear the in-process ADC token cache."""
    with _TOKEN_LOCK:
        _TOKEN_CACHE["token"] = None
        _TOKEN_CACHE["expires_at_mono"] = 0.0


def _adc_credential_paths():
    """Candidate ADC JSON paths in priority order (never reads or logs contents to stdout/stderr)."""
    paths = []
    env_cred = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "").strip()
    if env_cred:
        paths.append(pathlib.Path(env_cred))
    home = os.environ.get("HOME", "")
    if home:
        paths.append(pathlib.Path(home) / ".config/gcloud/application_default_credentials.json")
    if ADC_ROOT_PATH not in paths:
        paths.append(ADC_ROOT_PATH)
    return [p for p in paths if p.is_file()]


def _exchange_authorized_user_adc(cred_path):
    """Exchange authorized_user ADC refresh token in-process via stdlib urllib (zero disk token writes).

    Returns (access_token, ttl_seconds) or None if the credential file is not authorized_user.
    Never logs or includes credentials or OAuth response bodies in error messages.
    """
    try:
        cred = json.loads(cred_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(cred, dict) or cred.get("type") != "authorized_user":
        return None
    client_id = cred.get("client_id")
    client_secret = cred.get("client_secret")
    refresh_token = cred.get("refresh_token")
    if not all(isinstance(v, str) and v for v in (client_id, client_secret, refresh_token)):
        return None
    token_uri = cred.get("token_uri") or _OAUTH2_TOKEN_URL
    if not isinstance(token_uri, str) or not token_uri.startswith("https://"):
        token_uri = _OAUTH2_TOKEN_URL
    form = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": refresh_token,
    }).encode("utf-8")
    req = urllib.request.Request(
        token_uri, data=form,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"ADC token endpoint HTTP {exc.code}") from None
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise RuntimeError(f"ADC token exchange failed ({exc.__class__.__name__})") from None
    tok = body.get("access_token") if isinstance(body, dict) else None
    if not isinstance(tok, str) or not tok.strip():
        raise RuntimeError("ADC token endpoint returned empty access_token")
    raw_exp = body.get("expires_in")
    ttl = float(raw_exp) if isinstance(raw_exp, (int, float)) and not isinstance(raw_exp, bool) and raw_exp > 0 else 0.0
    return tok.strip(), ttl


def _gcloud_access_token(force_refresh=False):
    """Fetch ADC access token strictly in-process (stdlib OAuth2 RAM cache; zero subprocess, zero disk writes).

    Caches (token, expires_at_mono) strictly in RAM with a 300s proactive refresh margin.
    Never prints, logs, or writes tokens to disk, and never invokes external gcloud subprocesses.
    """
    with _TOKEN_LOCK:
        now = time.monotonic()
        cached_tok = _TOKEN_CACHE["token"]
        cached_exp = _TOKEN_CACHE["expires_at_mono"]
        if not force_refresh and cached_tok and now < cached_exp - _ADC_REFRESH_MARGIN_SEC:
            return cached_tok

    last_err = ""
    for cred_path in _adc_credential_paths():
        try:
            got = _exchange_authorized_user_adc(cred_path)
            if got is not None:
                tok, ttl = got
                with _TOKEN_LOCK:
                    _TOKEN_CACHE["token"] = tok
                    _TOKEN_CACHE["expires_at_mono"] = time.monotonic() + ttl
                return tok
        except RuntimeError as exc:
            last_err = str(exc)

    raise RuntimeError(f"failed to obtain in-process ADC token ({last_err or 'no authorized_user credentials'})")


def _l2_normalize(values):
    sq = math.sumprod(values, values) if hasattr(math, "sumprod") else sum(x * x for x in values)
    norm = math.sqrt(sq)
    if norm > 0.0:
        inv = 1.0 / norm
        return array.array("f", (x * inv for x in values))
    return array.array("f", values)


def embed_query(query_text, project=DEFAULT_PROJECT, location=DEFAULT_LOCATION,
                model=DEFAULT_EMBED_MODEL, dim=DEFAULT_EMBED_DIM, force_refresh_adc=False):
    """Embed a query string with Vertex AI gemini-embedding-001 (RETRIEVAL_QUERY, normalized).

    Uses in-process ADC token cache with a single automatic refresh retry on HTTP 401.
    """
    url = (f"https://{location}-aiplatform.googleapis.com/v1/projects/{project}"
           f"/locations/{location}/publishers/google/models/{model}:predict")
    payload = json.dumps({
        "instances": [{"content": query_text, "task_type": "RETRIEVAL_QUERY"}],
        "parameters": {"outputDimensionality": dim},
    }).encode("utf-8")
    body = None
    for attempt in range(2):
        token = _gcloud_access_token(force_refresh=(force_refresh_adc or attempt == 1))
        req = urllib.request.Request(
            url, data=payload,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as exc:
            if exc.code == 401 and attempt == 0:
                _clear_adc_token_cache()
                continue
            raise RuntimeError(f"Vertex AI HTTP {exc.code}") from None
    preds = (body or {}).get("predictions") or []
    if not preds:
        raise RuntimeError("Vertex AI returned no predictions")
    return _l2_normalize(preds[0]["embeddings"]["values"])


def _env_int(name, default):
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return default
    try:
        return int(raw.strip())
    except ValueError:
        return default


def _env_float(name, default):
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return default
    try:
        return float(raw.strip())
    except ValueError:
        return default


def _supports_mv_float16():
    try:
        memoryview(b"\x00\x00").cast("e")
        return True
    except (TypeError, ValueError):
        return False


_HAS_MV_FLOAT16 = _supports_mv_float16()


class VectorBackend:
    """Base protocol for corpus vector search backends (Stage 1-3).

    Stage 1-2 default: SqliteNumpyBackend (exact cosine scan over float16/float32 SQLite blobs).
    Stage 3 drop-in point: register a Cloud SQL pgvector or usearch HNSW backend under
    VECTOR_BACKENDS without changing find.py CLI, RRF fusion, or START.md invariants.
    """

    name = "base"

    def search(self, q_vec, root_name, top_k=120):
        """Return [(score, row_dict), ...] sorted by (-score, path, start_line)."""
        raise NotImplementedError


class SqliteNumpyBackend(VectorBackend):
    """Stage 1-2 SQLite + NumPy (with stdlib fallback) exact cosine vector backend.

    Automatically detects per-row float16 (dim * 2 bytes) and float32 (dim * 4 bytes) blobs,
    upcasting float16 to float32 during dot products for >0.9999 cosine accuracy, and emits a
    single stderr scale_warning when chunk count or scan latency crosses Stage 3 thresholds.
    """

    name = "sqlite"

    def __init__(self, vector_db=DEFAULT_VECTOR_DB, warn_chunks=None, warn_ms=None, immutable=False):
        self.immutable = immutable
        self.vector_db = pathlib.Path(vector_db)
        self._warn_chunks = warn_chunks
        self._warn_ms = warn_ms
        self.last_stats = None

    def search(self, q_vec, root_name, top_k=120):
        db_path = self.vector_db
        if not db_path.is_file():
            raise FileNotFoundError(f"vector DB not found: {db_path}")
        q_arr = _l2_normalize(q_vec)
        dim = len(q_arr)
        f16_bytes = dim * 2
        f32_bytes = dim * 4
        t0 = time.perf_counter()
        chunks_scanned = 0
        seen_dtypes = set()
        conn = sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro" + ("&immutable=1" if self.immutable else ""), uri=True)
        try:
            cur = conn.cursor()
            sql = ("SELECT id, path, root, start_line, end_line, heading, source_class, doc_date,"
                   " preview, embedding, sha256 FROM chunks")
            if root_name != "all":
                cur.execute(sql + " WHERE root = ?", (root_name,))
            else:
                cur.execute(sql)

            try:
                import numpy as np  # optional fast path
            except ImportError:
                np = None

            heap = []
            if np is not None:
                q_np = np.asarray(q_arr, dtype=np.float32)
                while True:
                    rows = cur.fetchmany(4096)
                    if not rows:
                        break
                    valid_f16 = []
                    valid_f32 = []
                    for r in rows:
                        blob = r[9]
                        if not blob:
                            continue
                        blen = len(blob)
                        if blen == f16_bytes:
                            valid_f16.append(r)
                        elif blen == f32_bytes:
                            valid_f32.append(r)
                    for dtype_name, np_dtype, valid in (
                        ("float16", np.float16, valid_f16),
                        ("float32", np.float32, valid_f32),
                    ):
                        if not valid:
                            continue
                        seen_dtypes.add(dtype_name)
                        chunks_scanned += len(valid)
                        buf = b"".join(r[9] for r in valid)
                        mat = np.frombuffer(buf, dtype=np_dtype).reshape(len(valid), dim)
                        if np_dtype is np.float16:
                            mat = mat.astype(np.float32)
                        scores = mat @ q_np
                        for r, sc in zip(valid, scores.tolist()):
                            item = (sc, -r[3], r[1], r)
                            if len(heap) < top_k:
                                heapq.heappush(heap, item)
                            elif item > heap[0]:
                                heapq.heapreplace(heap, item)
            else:
                q_tuple = tuple(q_arr)
                sumprod = getattr(math, "sumprod", None)
                unpack_f16 = None if _HAS_MV_FLOAT16 else struct.Struct(f"{dim}e").unpack
                while True:
                    rows = cur.fetchmany(4096)
                    if not rows:
                        break
                    for r in rows:
                        blob = r[9]
                        if not blob:
                            continue
                        blen = len(blob)
                        if blen == f16_bytes:
                            seen_dtypes.add("float16")
                            chunks_scanned += 1
                            vec = memoryview(blob).cast("e") if _HAS_MV_FLOAT16 else unpack_f16(blob)
                        elif blen == f32_bytes:
                            seen_dtypes.add("float32")
                            chunks_scanned += 1
                            vec = memoryview(blob).cast("f")
                        else:
                            continue
                        sc = (sumprod(q_tuple, vec) if sumprod is not None
                              else sum(a * b for a, b in zip(q_tuple, vec)))
                        item = (sc, -r[3], r[1], r)
                        if len(heap) < top_k:
                            heapq.heappush(heap, item)
                        elif item > heap[0]:
                            heapq.heapreplace(heap, item)
        finally:
            conn.close()

        scan_ms = (time.perf_counter() - t0) * 1000.0
        warn_chunks = (self._warn_chunks if self._warn_chunks is not None
                       else _env_int("CORPUS_VECTOR_WARN_CHUNKS", DEFAULT_VECTOR_WARN_CHUNKS))
        warn_ms = (self._warn_ms if self._warn_ms is not None
                   else _env_float("CORPUS_VECTOR_WARN_MS", DEFAULT_VECTOR_WARN_MS))
        scale_warning = None
        if chunks_scanned >= warn_chunks or scan_ms >= warn_ms:
            scale_warning = (
                f"find: scale_warning: sqlite vector scan read {chunks_scanned:,} chunks in"
                f" {scan_ms:.1f} ms (thresholds: {warn_chunks:,} chunks / {warn_ms:.0f} ms);"
                f" consider promoting to Stage 3 Cloud SQL pgvector or usearch HNSW backend"
            )
            sys.stderr.write(scale_warning + "\n")
        self.last_stats = {
            "backend": self.name,
            "chunks": chunks_scanned,
            "scan_ms": round(scan_ms, 3),
            "dtypes": tuple(sorted(seen_dtypes)),
            "scale_warning": scale_warning,
        }

        ranked = sorted(heap, key=lambda x: (-x[0], x[3][1].encode("utf-8"), x[3][3]))
        out = []
        for sc, _, _, r in ranked:
            out.append((float(sc), {
                "id": r[0], "path": r[1], "root": r[2], "start_line": r[3], "end_line": r[4],
                "heading": r[5], "source_class": r[6], "doc_date": r[7], "preview": r[8], "sha256": r[10],
            }))
        return out


def _pg_sql_str(value):
    if "\x00" in value:
        raise ValueError("null byte in SQL string")
    return "'" + value.replace("'", "''") + "'"


class PgVectorBackend(VectorBackend):
    """Stage 3 PostgreSQL + pgvector HNSW backend querying v1 corpus_chunks or v2 corpus_search_hybrid_v2."""

    name = "pg"

    def __init__(self, pg_container=DEFAULT_PG_CONTAINER, pg_db=DEFAULT_PG_DB,
                 release_id=None, ef_search=DEFAULT_PG_EF_SEARCH, vector_db=None,
                 pg_schema="auto", no_cache=False):
        self.pg_container = pg_container or DEFAULT_PG_CONTAINER
        self.pg_db = pg_db or DEFAULT_PG_DB
        self.release_id = release_id
        self.ef_search = ef_search
        self.pg_schema = pg_schema or "auto"
        self.no_cache = bool(no_cache)
        self.last_stats = None

    def _run_psql(self, sql):
        cmd = self._transport_cmd()
        try:
            proc = subprocess.run(cmd, input=sql, capture_output=True, text=True, encoding="utf-8")
        except OSError as e:
            raise RuntimeError(f"pg vector backend failed to start psql: {e}") from None
        if proc.returncode != 0:
            detail = " ".join(proc.stderr.strip().splitlines()) or f"exit status {proc.returncode}"
            raise RuntimeError(f"pg vector backend psql failed: {detail}")
        return proc.stdout

    def lookup_query_cache(self, query_hash, model=DEFAULT_EMBED_MODEL, dim=DEFAULT_EMBED_DIM):
        if self.no_cache:
            return None
        sql = (
            "BEGIN READ ONLY;\n"
            "SET LOCAL ROLE corpus_reader;\n"
            f"SELECT embedding::text FROM corpus_query_embed_cache "
            f"WHERE query_hash = {_pg_sql_str(query_hash)} AND model = {_pg_sql_str(model)} "
            f"AND dim = {int(dim)} AND expires_at > now() LIMIT 1;\n"
            "COMMIT;\n"
        )
        try:
            out = self._run_psql(sql).strip()
        except RuntimeError:
            return None
        if not out or not out.startswith("["):
            return None
        try:
            return _l2_normalize([float(x) for x in out.strip("[]").split(",") if x.strip()])
        except ValueError:
            return None

    def store_query_cache(self, query_hash, q_vec, model=DEFAULT_EMBED_MODEL, dim=DEFAULT_EMBED_DIM, ttl_sec=604800):
        if self.no_cache or len(q_vec) != dim:
            return
        vec_lit = "[" + ",".join(repr(float(x)) for x in _l2_normalize(q_vec)) + "]"
        sql = (
            "BEGIN;\n"
            "SET LOCAL ROLE corpus_reader;\n"
            f"SELECT corpus_put_query_embed_cache({_pg_sql_str(query_hash)}, {_pg_sql_str(model)}, "
            f"{int(dim)}, {_pg_sql_str(vec_lit)}::halfvec({int(dim)}), {int(ttl_sec)});\n"
            "COMMIT;\n"
        )
        try:
            self._run_psql(sql)
        except RuntimeError:
            pass

    def search_v2(self, q_vec, root_name, query_text="", top_k=20, per_doc_cap=PER_FILE, mode="hybrid"):
        if mode == "hybrid":
            q_arr = _l2_normalize(q_vec)
            dim = len(q_arr)
            if dim <= 0 or not all(math.isfinite(x) for x in q_arr):
                raise ValueError("pg v2 backend requires a finite query vector")
            vec_sql = f"{_pg_sql_str('[' + ','.join(repr(float(x)) for x in q_arr) + ']')}::halfvec({dim})"
        else:
            vec_sql = "NULL"
        rid_expr = (_pg_sql_str(self.release_id) if self.release_id
                    else "(SELECT release_id FROM corpus_current LIMIT 1)")
        root_val = root_name or "all"
        sql = (
            "BEGIN READ ONLY;\n"
            "SET LOCAL ROLE corpus_reader;\n"
            f"SELECT path, root, start_line, end_line, sha256, chunk_sha256, source_class, "
            f"authority_tier, heading, score, COALESCE(sem_score, 0), lex_tier, "
            f"COALESCE(ruling_state, ''), COALESCE(canonical_path, '') "
            f"FROM corpus_search_hybrid_v2({rid_expr}, {_pg_sql_str(root_val)}, {_pg_sql_str(mode)}, "
            f"{vec_sql}, {_pg_sql_str(query_text or '')}, {int(top_k)}, {int(per_doc_cap)});\n"
            "COMMIT;\n"
        )
        t0 = time.perf_counter()
        raw = self._run_psql(sql)
        out = []
        for line in raw.splitlines():
            if not line:
                continue
            cols = line.split("\t")
            if len(cols) < 14:
                raise RuntimeError(f"pg v2 backend returned malformed row: {line!r}")
            (path, hroot, sl, el, sha, csha, scls, atier, heading, sc, ssc, ltier, rstate, cpath) = cols[:14]
            out.append((float(ssc), {
                "id": None, "path": path, "root": hroot, "start_line": int(sl), "end_line": int(el),
                "heading": heading, "source_class": scls, "authority_tier": int(atier),
                "doc_date": "", "preview": "", "sha256": sha, "chunk_sha256": csha,
                "hybrid_score": float(sc), "lex_tier": ltier,
                "ruling_state": rstate or None, "canonical_path": cpath or None,
            }))
        ms = (time.perf_counter() - t0) * 1000.0
        self.last_stats = {"backend": "pg-v2", "chunks": len(out), "scan_ms": round(ms, 3), "release_id": self.release_id}
        return out

    def _transport_cmd(self):
        psql = os.environ.get("CORPUS_PSQL", "").strip()
        if psql:
            return shlex.split(psql) + list(_PG_PSQL_OPTS)
        return [
            "docker", "exec", "-u", "postgres", "-i", self.pg_container,
            "psql", "-U", "postgres", "-d", self.pg_db,
            *_PG_PSQL_OPTS,
        ]

    def search(self, q_vec, root_name, top_k=120):
        q_arr = _l2_normalize(q_vec)
        dim = len(q_arr)
        if dim <= 0 or not all(math.isfinite(x) for x in q_arr):
            raise ValueError("pg vector backend requires a non-empty finite query vector")
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
            raise ValueError(f"top_k must be a positive integer, not {top_k!r}")
        vec_lit = "[" + ",".join(repr(float(x)) for x in q_arr) + "]"
        rid_expr = (_pg_sql_str(self.release_id) if self.release_id
                    else "(SELECT release_id FROM corpus_current LIMIT 1)")
        root_clause = (f" AND path LIKE {_pg_sql_str(root_name + '/%')}"
                       if root_name and root_name != "all" else "")
        vec_expr = f"CAST({_pg_sql_str(vec_lit)} AS :pg_vtype({dim}))"
        sql = (
            "BEGIN READ ONLY;\n"
            "SET LOCAL ROLE corpus_reader;\n"
            f"SET LOCAL hnsw.ef_search = {int(self.ef_search)};\n"
            "SELECT r.release_id AS pg_rid,"
            " CASE WHEN r.manifest->'recipe'->>'dtype' = 'float32' THEN 'vector' ELSE 'halfvec' END AS pg_vtype"
            f" FROM corpus_releases r WHERE r.release_id = {rid_expr} LIMIT 1 \\gset\n"
            "\\if :{?pg_rid}\n"
            "SELECT '__rid__', :'pg_rid';\n"
            f"SELECT 'row', path, start_line, end_line, source_class, sha256, -(embedding <#> {vec_expr})"
            f" FROM corpus_chunks WHERE release_id = :'pg_rid'{root_clause}"
            f" ORDER BY embedding <#> {vec_expr} ASC, path COLLATE \"C\", start_line LIMIT {top_k};\n"
            "\\endif\n"
            "COMMIT;\n"
        )
        cmd = self._transport_cmd()
        t0 = time.perf_counter()
        try:
            proc = subprocess.run(cmd, input=sql, capture_output=True, text=True, encoding="utf-8")
        except OSError as e:
            raise RuntimeError(f"pg vector backend failed to start psql: {e}") from None
        if proc.returncode != 0:
            detail = " ".join(proc.stderr.strip().splitlines()) or f"exit status {proc.returncode}"
            raise RuntimeError(f"pg vector backend psql failed: {detail}")
        rid = self.release_id
        out = []
        for line in proc.stdout.splitlines():
            if not line:
                continue
            cols = line.split("\t")
            if cols[0] == "__rid__" and len(cols) >= 2:
                rid = cols[1] or rid
                continue
            if cols[0] == "row":
                if len(cols) < 7:
                    raise RuntimeError(f"pg vector backend returned malformed row: {line!r}")
                path, start_s, end_s, source_class, sha256, score_s = cols[1:7]
            elif len(cols) >= 6:
                path, start_s, end_s, source_class, sha256, score_s = cols[:6]
            else:
                raise RuntimeError(f"pg vector backend returned malformed row: {line!r}")
            out.append((float(score_s), {
                "id": None,
                "path": path,
                "root": path.split("/", 1)[0],
                "start_line": int(start_s),
                "end_line": int(end_s),
                "heading": "",
                "source_class": source_class,
                "doc_date": "",
                "preview": "",
                "sha256": sha256,
            }))
        ms = (time.perf_counter() - t0) * 1000.0
        self.last_stats = {
            "backend": "pg",
            "chunks": len(out),
            "scan_ms": round(ms, 3),
            "release_id": rid,
        }
        return out


VECTOR_BACKENDS = {
    "sqlite": SqliteNumpyBackend,
    "pg": PgVectorBackend,
}


def get_vector_backend(backend=DEFAULT_VECTOR_BACKEND, vector_db=DEFAULT_VECTOR_DB, **kwargs):
    """Resolve a VectorBackend instance by name (default 'sqlite') or pass-through instance."""
    if isinstance(backend, VectorBackend):
        return backend
    cls = VECTOR_BACKENDS.get(backend)
    if cls is None:
        raise ValueError(
            f"unknown vector backend {backend!r}; available: {', '.join(sorted(VECTOR_BACKENDS))}"
        )
    if backend == "pg":
        return cls(**kwargs)
    return cls(vector_db=vector_db, **kwargs)


def semantic_search(vector_db, q_vec, root_name, top_k=120, backend=DEFAULT_VECTOR_BACKEND):
    """Fast cosine similarity over normalized float16/float32 blobs; returns [(score, row_dict)]."""
    vec_backend = get_vector_backend(backend=backend, vector_db=vector_db)
    return vec_backend.search(q_vec, root_name, top_k=top_k)


def _plain_rels(corpus_root, name):
    """Markdown files searched under a plain root, honoring PLAIN_SUBDIRS and NOT_SEARCHED."""
    subs = PLAIN_SUBDIRS.get(name)
    bases = [corpus_root / name / s for s in subs] if subs else [corpus_root / name]
    skip = NOT_SEARCHED.get(name, ())
    out = [p.relative_to(corpus_root).as_posix() for base in bases if base.is_dir()
           for p in base.rglob("*.md") if p.is_file() and p.name not in skip]
    return sorted(out, key=lambda s: s.encode("utf-8"))


def _plain_class_and_date(root_name, rel, fm):
    if root_name == "github":
        d = fm.get("date_copied")
        return "docs", f"copied {d}" if d else "undated"
    if root_name == "philschmid":
        d, c = fm.get("date_published"), fm.get("date_copied")
        return "writing", (f"published {d}" if d else "undated") + (f", copied {c}" if c else "")
    if root_name == "docs":
        name = rel.rsplit("/", 1)[-1]
        cls = "synthesis" if name.startswith("00-") else "docs"
        d = fm.get("date") or fm.get("date_copied") or "undated"
        return cls, d
    if root_name == "theory":
        return "theory note", fm.get("written") or "undated"
    cls = "transcript"
    d = fm.get("upload_date")
    if not d:
        m = YT_DATE.search(rel)
        d = m.group(1) if m else ""
    ch = fm.get("channel") or (rel.split("/")[1] if "/" in rel else "")
    date_str = f"{ch}, {d}" if (ch and d) else (d or ch or "undated")
    return cls, date_str


def _search_plain_root(corpus_root, root_name, regs, needles):
    """Lexical search for docs/, theory/, youtube/, github/ and philschmid/ roots."""
    rels = _plain_rels(corpus_root, root_name)
    out = []
    for rel in rels:
        data = (corpus_root / rel).read_bytes()
        text = data.decode("utf-8", errors="replace")
        count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
        low = text.lower()
        if not all(any(n in low for n in ns) for ns in needles):
            continue
        lines = text.split("\n")
        fm, start = front_matter(lines)
        paths, sects, heads = outline(lines, start)
        first, end = start, len(lines)
        where = [[i for i in range(first, end) if r.search(lines[i])] for r in regs]
        title = fm.get("title") or ""
        in_title = sum(1 for r in regs if r.search(title))
        cls, date_str = _plain_class_and_date(root_name, rel, fm)
        hits = {}
        for i in sorted(set(j for w in where for j in w)):
            head = " › ".join(h for _, h in paths[i])
            in_head = [bool(r.search(head)) for r in regs]
            near = [any(abs(j - i) <= WINDOW for j in w) for w in where]
            if not all(n or h for n, h in zip(near, in_head)):
                continue
            a, b = section(i, lines, sects, heads, first, end)
            on_line = sum(1 for r in regs if r.search(lines[i]))
            key = (rel, a)
            if key in hits and hits[key]["on_line"] >= on_line:
                continue
            occ = sum(len(r.findall(lines[j])) for r in regs for j in range(a, b + 1))
            hits[key] = {"rel": rel, "a": a, "b": b, "i": i, "on_line": on_line, "title": in_title,
                         "head": sum(in_head), "density": round(occ / max(b - a + 1, 5), 1),
                         "cls": cls, "date": date_str, "count": count, "source": None,
                         "path": head or title or "(no heading)",
                         "line": clip(lines[i], next((m.group(0) for r in regs
                                                      for m in [r.search(lines[i])] if m), ""))}
        out.extend(hits.values())
    return out, len(rels)


def _semantic_to_hit(corpus_root, row, ctxs, regs, data=None):
    """Materialize a semantic DB chunk into a full find.py hit dict with canonical metadata."""
    rel = row["path"]
    fpath = corpus_root / rel
    if not fpath.is_file():
        return None
    h_root = row["root"]
    rec, dates, confs = {}, {}, []
    if h_root in ctxs:
        rec = ctxs[h_root]["manifest"].get(rel, {})
        if left_out(rec):
            return None
        dates = ctxs[h_root]["dates"]
        confs = ctxs[h_root]["confs"]
    if data is None:
        data = fpath.read_bytes()
    text = data.decode("utf-8", errors="replace")
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    if count == 0:
        return None
    lines = text.split("\n")
    fm, start = front_matter(lines)
    paths, _, _ = outline(lines, start)
    sa = max(0, min(row["start_line"] - 1, count - 1))
    sb = max(sa, min(row["end_line"] - 1, count - 1))

    # Pick representative line: prefer a query match, else an overlapping conflict line, else first body line
    best_i = None
    best_match = ""
    best_hits = 0
    for j in range(sa, sb + 1):
        hits_j = sum(1 for r in regs if r.search(lines[j]))
        if hits_j > best_hits:
            best_hits = hits_j
            best_i = j
            best_match = next((m.group(0) for r in regs for m in [r.search(lines[j])] if m), "")
    if best_i is None and confs:
        for c in confs:
            for v in c["values"]:
                if overlaps(v, rel, sa + 1, sb + 1):
                    best_i = max(sa, min(v["lines"][0] - 1, sb))
                    break
            if best_i is not None:
                break
    if best_i is None:
        best_i = next((j for j in range(sa, sb + 1) if lines[j].strip() and not HEADING.match(lines[j])), sa)

    a, b = sa, sb
    if b - a + 1 > SPAN:
        a = max(sa, best_i - SPAN // 2)
        b = min(sb, a + SPAN - 1)
        a = max(sa, b - SPAN + 1)
    while b > best_i and not lines[b].strip():
        b -= 1
    while a < best_i and not lines[a].strip():
        a += 1

    if h_root in ROOTS:
        use(h_root)
        cls = class_name(rel)
        date_str = date_of(rel, rec, fm, dates)
    else:
        cls, date_str = _plain_class_and_date(h_root, rel, fm)

    head = " › ".join(h for _, h in paths[best_i]) if best_i < len(paths) else ""
    title = rec.get("title") or fm.get("title") or ""
    return {
        "rel": rel, "a": a, "b": b, "i": best_i, "on_line": best_hits, "title": 0, "head": 0,
        "density": 0.0, "cls": cls, "date": date_str, "count": count, "source": rec.get("source"),
        "path": head or row.get("heading") or title or "(no heading)",
        "line": clip(lines[best_i], best_match) if best_i < len(lines) else row.get("preview", ""),
    }


def _load_root_context(corpus_root, root_name, terms):
    use(root_name)
    manifest, dates = records(corpus_root)
    alias_recs = alias_records(corpus_root, manifest)
    alts = expand(terms, aliases(alias_recs))
    regs = [pattern(a) for a in alts]
    needles = [sorted({max(words, key=len) for words in a}) for a in alts]
    confs = conflict_records(corpus_root, manifest)
    al = Aliases(alias_recs)
    changes = Changes(corpus_root, manifest)
    return {
        "manifest": manifest, "dates": dates, "alias_recs": alias_recs,
        "regs": regs, "needles": needles, "confs": confs, "al": al, "changes": changes,
    }


def _is_specific_token(tok):
    """True for a technical identifier or long word suitable for single-term relaxed lexical recall."""
    return len(tok) >= 8 or any(ch.isdigit() or ch in "_-./" for ch in tok)


def _dedupe_terms(terms):
    """Deduplicate single/multi-word term lists while preserving order (prevents alias MSM inflation)."""
    out, seen = [], set()
    for t in terms:
        key = tuple(t)
        if key and key not in seen:
            seen.add(key)
            out.append(list(t))
    return out


def _relaxed_search_file(corpus_root, rel, rec, dates, regs, needles, is_palantir_or_ant, root_name,
                         data=None, min_terms=1):
    """Tier-2 MSM / Tier-3 OR-scored lexical fallback for hybrid mode.

    When min_terms >= 2 (Tier-2 relaxed_msm), requires >= min_terms distinct query terms in window/heading
    OR at least one specific technical identifier. When min_terms == 1 (Tier-3 relaxed_or_fallback),
    accepts any single matching query term to prevent eligible false-zeros.
    """
    if data is None:
        data = (corpus_root / rel).read_bytes()
    text = data.decode("utf-8", errors="replace")
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    low = text.lower()
    matched_idx = [k for k, ns in enumerate(needles) if any(n in low for n in ns)]
    if not matched_idx:
        return []
    if min_terms >= 2 and len(matched_idx) < min_terms and not any(
        _is_specific_token(n) for k in matched_idx for n in needles[k]
    ):
        return []
    if "/api/" in rel:
        cut = API_BODY.search(text)
        if cut:
            text = text[:cut.start()]
    lines = text.split("\n")
    fm, start = front_matter(lines)
    paths, sects, heads = outline(lines, start)
    if is_palantir_or_ant:
        use(root_name)
        first, end = region(rel, lines, start, paths, heads)
        cls = class_name(rel)
        date_str = date_of(rel, rec, fm, dates)
    else:
        first, end = start, len(lines)
        cls, date_str = _plain_class_and_date(root_name, rel, fm)
    sub_regs = [regs[k] for k in matched_idx]
    sub_weights = [
        max((min(len(n), 20) + (12 if _is_specific_token(n) else 0)) for n in needles[k])
        for k in matched_idx
    ]
    where = [[i for i in range(first, end) if r.search(lines[i])] for r in sub_regs]
    title = rec.get("title") or fm.get("title") or ""
    in_title = sum(1 for r in sub_regs if r.search(title))
    hits = {}
    for i in sorted(set(j for w in where for j in w)):
        head = " › ".join(h for _, h in paths[i])
        in_head = [bool(r.search(head)) for r in sub_regs]
        near = [any(abs(j - i) <= WINDOW for j in w) for w in where]
        matched_here = sum(1 for n, h in zip(near, in_head) if n or h)
        spec_score = sum(w for w, n, h in zip(sub_weights, near, in_head) if n or h)
        if min_terms >= 2 and matched_here < min_terms:
            # Allow below-threshold hit in Tier 2 only if it matches a specific identifier
            if not any((n or h) and any(_is_specific_token(nd) for nd in needles[matched_idx[idx]])
                       for idx, (n, h) in enumerate(zip(near, in_head))):
                continue
        a, b = section(i, lines, sects, heads, first, end)
        on_line = sum(1 for r in sub_regs if r.search(lines[i]))
        key = (rel, a)
        if key in hits and (hits[key]["spec_score"], hits[key]["on_line"]) >= (spec_score, on_line):
            continue
        occ = sum(len(r.findall(lines[j])) for r in sub_regs for j in range(a, b + 1))
        hits[key] = {"rel": rel, "a": a, "b": b, "i": i, "on_line": on_line, "title": in_title,
                     "head": sum(in_head), "density": round(occ / max(b - a + 1, 5), 1),
                     "matched_terms": matched_here, "spec_score": spec_score,
                     "cls": cls, "date": date_str, "count": count,
                     "source": rec.get("source"), "path": head or title or "(no heading)",
                     "line": clip(lines[i], next((m.group(0) for r in sub_regs
                                                  for m in [r.search(lines[i])] if m), ""))}
    return list(hits.values())


def _collect_hybrid_lexical(corpus_root, target_roots, ctxs, terms, word_terms, sig_terms,
                            withdrawn=None, tier_out=None):
    """Single-pass file read for 3-tier post-eligibility hybrid lexical search.

    Tier 1 (`strict_and`): phrase -> all words within WINDOW/heading.
    Tier 2 (`relaxed_msm`): ceil(0.6 * N_unique_sig_terms) or specific identifier.
    Tier 3 (`relaxed_or_fallback`): any deduplicated significant term (or any word term if all stopwords).
    Decides tier transitions strictly on post-eligibility (non-withdrawn) hits.
    """
    withdrawn_set = set(withdrawn or ())

    def _record_tier(name):
        if isinstance(tier_out, dict):
            tier_out["tier"] = name

    def build_spec(rname, tlist):
        if rname in ROOTS:
            alts = expand(tlist, aliases(ctxs[rname]["alias_recs"]))
        else:
            alts = [[t] for t in tlist]
        # Deduplicate equivalent expanded alias groups so aliases never inflate MSM slots.
        dedup_alts, seen_groups = [], set()
        for a in alts:
            group_key = frozenset(tuple(words) for words in a)
            if group_key and group_key not in seen_groups:
                seen_groups.add(group_key)
                dedup_alts.append(a)
        regs = [pattern(a) for a in dedup_alts]
        needles = [sorted({max(words, key=len) for words in a}) for a in dedup_alts]
        return regs, needles

    dedup_sig = _dedupe_terms(sig_terms)
    dedup_words = _dedupe_terms(word_terms)
    fallback_terms = dedup_sig or dedup_words

    def _msm_threshold(n_groups):
        return max(2, math.ceil(0.6 * n_groups)) if n_groups >= 2 else 1

    do_word_stage = len(terms) == 1 and len(terms[0]) > 1
    searched_files = 0
    stage1_hits, stage1_withdrawn, stage2_candidates, stage3_candidates = [], [], [], []
    specs_by_root = {}

    for rname in target_roots:
        if not (corpus_root / rname).is_dir():
            continue
        s1 = build_spec(rname, terms)
        s2 = build_spec(rname, word_terms) if do_word_stage else None
        s3 = build_spec(rname, fallback_terms) if fallback_terms else None
        specs_by_root[rname] = (s1, s2, s3)
        any_needles = sorted({
            n for sp in (s1, s2, s3) if sp is not None for ns in sp[1] for n in ns
        }, key=len, reverse=True)
        any_bytes = [n.encode("utf-8") for n in any_needles]

        if rname in ROOTS:
            ctx = ctxs[rname]
            use(rname)
            rels = candidates(corpus_root, ctx["manifest"])
        else:
            rels = _plain_rels(corpus_root, rname)
        searched_files += len(rels)

        for rel in rels:
            data = (corpus_root / rel).read_bytes()
            low_b = data.lower()
            if not any(nb in low_b for nb in any_bytes):
                continue
            low = low_b.decode("utf-8", errors="replace")
            got_s1 = []
            if all(any(n in low for n in ns) for ns in s1[1]):
                if rname in ROOTS:
                    use(rname)
                    got_s1 = search_file(
                        corpus_root, rel, ctxs[rname]["manifest"].get(rel, {}),
                        ctxs[rname]["dates"], s1[0], s1[1])
                else:
                    got_s1 = _search_plain_file(corpus_root, rname, rel, data, s1[0], s1[1])
            if got_s1:
                if rel in withdrawn_set:
                    stage1_withdrawn.extend(got_s1)
                else:
                    stage1_hits.extend(got_s1)
            elif not stage1_hits:
                if s2 is not None and all(any(n in low for n in ns) for ns in s2[1]):
                    stage2_candidates.append((rname, rel, data))
                elif s3 is not None:
                    stage3_candidates.append((rname, rel, data))

    if stage1_hits:
        _record_tier("strict_and")
        return stage1_hits + stage1_withdrawn, searched_files

    eligible_s2, withdrawn_s2 = [], []
    if stage2_candidates:
        for rname, rel, data in stage2_candidates:
            s2 = specs_by_root[rname][1]
            if rname in ROOTS:
                use(rname)
                got_s2 = search_file(
                    corpus_root, rel, ctxs[rname]["manifest"].get(rel, {}),
                    ctxs[rname]["dates"], s2[0], s2[1])
            else:
                got_s2 = _search_plain_file(corpus_root, rname, rel, data, s2[0], s2[1])
            if got_s2:
                if rel in withdrawn_set:
                    withdrawn_s2.extend(got_s2)
                else:
                    eligible_s2.extend(got_s2)
        if eligible_s2:
            _record_tier("strict_and")
            return eligible_s2 + stage1_withdrawn + withdrawn_s2, searched_files

    # Tier 2: relaxed_msm (post-eligibility, threshold from per-root deduplicated alias groups)
    pool = stage2_candidates + stage3_candidates
    eligible_msm, withdrawn_msm = [], []
    any_msm = False
    for rname, rel, data in pool:
        s3 = specs_by_root[rname][2]
        if s3 is None:
            continue
        r_msm = _msm_threshold(len(s3[1]))
        if r_msm < 2:
            continue
        any_msm = True
        is_struct = rname in ROOTS
        rec = ctxs[rname]["manifest"].get(rel, {}) if is_struct else {}
        dates = ctxs[rname]["dates"] if is_struct else {}
        got_msm = _relaxed_search_file(
            corpus_root, rel, rec, dates, s3[0], s3[1], is_struct, rname,
            data=data, min_terms=r_msm)
        if got_msm:
            if rel in withdrawn_set:
                withdrawn_msm.extend(got_msm)
            else:
                eligible_msm.extend(got_msm)
    if any_msm and eligible_msm:
        _record_tier("relaxed_msm")
        return eligible_msm + stage1_withdrawn + withdrawn_s2 + withdrawn_msm, searched_files

    # Tier 3: relaxed_or_fallback (post-eligibility, >= 1 term)
    eligible_or, withdrawn_or = [], []
    for rname, rel, data in pool:
        s3 = specs_by_root[rname][2]
        if s3 is None:
            continue
        is_struct = rname in ROOTS
        rec = ctxs[rname]["manifest"].get(rel, {}) if is_struct else {}
        dates = ctxs[rname]["dates"] if is_struct else {}
        got_or = _relaxed_search_file(
            corpus_root, rel, rec, dates, s3[0], s3[1], is_struct, rname,
            data=data, min_terms=1)
        if got_or:
            if rel in withdrawn_set:
                withdrawn_or.extend(got_or)
            else:
                eligible_or.extend(got_or)
    _record_tier("relaxed_or_fallback")
    return eligible_or + stage1_withdrawn + withdrawn_s2 + withdrawn_msm + withdrawn_or, searched_files


def _search_plain_file(corpus_root, root_name, rel, data, regs, needles):
    text = data.decode("utf-8", errors="replace")
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    low = text.lower()
    if not all(any(n in low for n in ns) for ns in needles):
        return []
    lines = text.split("\n")
    fm, start = front_matter(lines)
    paths, sects, heads = outline(lines, start)
    first, end = start, len(lines)
    where = [[i for i in range(first, end) if r.search(lines[i])] for r in regs]
    title = fm.get("title") or ""
    in_title = sum(1 for r in regs if r.search(title))
    cls, date_str = _plain_class_and_date(root_name, rel, fm)
    hits = {}
    for i in sorted(set(j for w in where for j in w)):
        head = " › ".join(h for _, h in paths[i])
        in_head = [bool(r.search(head)) for r in regs]
        near = [any(abs(j - i) <= WINDOW for j in w) for w in where]
        if not all(n or h for n, h in zip(near, in_head)):
            continue
        a, b = section(i, lines, sects, heads, first, end)
        on_line = sum(1 for r in regs if r.search(lines[i]))
        key = (rel, a)
        if key in hits and hits[key]["on_line"] >= on_line:
            continue
        occ = sum(len(r.findall(lines[j])) for r in regs for j in range(a, b + 1))
        hits[key] = {"rel": rel, "a": a, "b": b, "i": i, "on_line": on_line, "title": in_title,
                     "head": sum(in_head), "density": round(occ / max(b - a + 1, 5), 1),
                     "cls": cls, "date": date_str, "count": count, "source": None,
                     "path": head or title or "(no heading)",
                     "line": clip(lines[i], next((m.group(0) for r in regs
                                                  for m in [r.search(lines[i])] if m), ""))}
    return list(hits.values())


def find_hybrid(corpus_root, terms, cap, root_name="all", vector_db=DEFAULT_VECTOR_DB,
                project=DEFAULT_PROJECT, embed_fn=None, backend=DEFAULT_VECTOR_BACKEND, state=None,
                pg_container=DEFAULT_PG_CONTAINER, pg_db=DEFAULT_PG_DB, fts_db=None, no_cache=False,
                pg_schema="auto", release_id=None):
    """Hybrid lexical + Contextual semantic search fused via RRF(k=60).

    Uses chunk_fts via fts_search when fts_db names an index holding chunk_fts (R45),
    falling back to _collect_hybrid_lexical otherwise. Preserves 100% of palantir/START.md
    conflict, announced, published, alias, source-class, and answer checklist invariants.
    """
    state = state if state is not None else release_state()
    target_roots = list(HYBRID_ROOTS) if root_name == "all" else [root_name]
    ctxs = {}
    for rname in target_roots:
        if rname in ROOTS and (corpus_root / rname).is_dir():
            ctxs[rname] = _load_root_context(corpus_root, rname, terms)

    top_k = max(cap * 6, 120)
    word_terms = [[w] for t in terms for w in t]
    lex_source = "scan"
    fts_regs = None
    got = None
    stale_seen = set()
    if fts_db is not None:
        kept = offline_terms(terms)
        fts_alts = expand(kept, aliases([r for c in ctxs.values() for r in c["alias_recs"]]))
        fts_alts = [a for k, a in enumerate(fts_alts) if a not in fts_alts[:k]]
        fts_regs = [pattern(a) for a in fts_alts]
        got = fts_search(corpus_root, fts_db, fts_alts, target_roots, ctxs, state, regs=fts_regs,
                         stale_seen=stale_seen, tiered=True)
    if got is not None:
        lex_source = "fts"
        lex_hits, searched_files = got
    else:
        sig_terms = [t for t in word_terms if t[0] not in HYBRID_STOPWORDS and len(t[0]) >= 2]
        lex_hits, searched_files = _collect_hybrid_lexical(
            corpus_root, target_roots, ctxs, terms, word_terms, sig_terms,
            withdrawn=state["withdrawn"])
        state["withdrawn_count"] += sum(h["rel"] in state["withdrawn"] for h in lex_hits)
        lex_hits = [h for h in lex_hits if h["rel"] not in state["withdrawn"]]
        lex_hits.sort(key=lambda h: (-h.get("matched_terms", 0), -h.get("spec_score", 0), *rank(h)))
    lex_hits = lex_hits[:top_k]
    plain_regs = [pattern([t]) for t in word_terms]
    query_text = " ".join(" ".join(t) for t in terms)
    use_v2 = (backend == "pg" and pg_schema == "2") or (isinstance(backend, PgVectorBackend) and backend.pg_schema == "2")
    if isinstance(backend, VectorBackend):
        vec_backend = backend
    elif backend == "pg":
        vec_backend = get_vector_backend(
            backend=backend,
            pg_container=pg_container,
            pg_db=pg_db,
            release_id=(release_id or state.get("release_id") or state.get("id")),
            pg_schema=pg_schema,
            no_cache=no_cache,
        )
    else:
        vec_backend = get_vector_backend(backend=backend, vector_db=vector_db)
    q_hash = hashlib.sha256(f"{query_text.strip().lower()}:{DEFAULT_EMBED_MODEL}:{DEFAULT_EMBED_DIM}".encode("utf-8")).hexdigest()
    q_vec = None
    if use_v2 and embed_fn is None and not no_cache and isinstance(vec_backend, PgVectorBackend):
        q_vec = vec_backend.lookup_query_cache(q_hash)
    if q_vec is None:
        q_vec = embed_fn(query_text) if embed_fn is not None else embed_query(query_text, project=project)
        if use_v2 and embed_fn is None and not no_cache and isinstance(vec_backend, PgVectorBackend):
            vec_backend.store_query_cache(q_hash, q_vec)
    if use_v2 and isinstance(vec_backend, PgVectorBackend):
        sem_rows = vec_backend.search_v2(q_vec, root_name, query_text=query_text, top_k=top_k, per_doc_cap=PER_FILE)
    else:
        sem_rows = vec_backend.search(q_vec, root_name, top_k=top_k)

    # Reciprocal Rank Fusion (k = 60)
    fused = []
    for lex_rank, h in enumerate(lex_hits[:top_k], 1):
        item = dict(h)
        item["rrf"] = 1.0 / (RRF_K + lex_rank)
        item["lex_rank"] = lex_rank
        item["sem_rank"] = None
        item["sem_score"] = None
        fused.append(item)

    sem_valid = 0
    cache = {}
    for sem_rank, (score, row) in enumerate(sem_rows, 1):
        rel = row["path"]
        if rel not in cache:
            try:
                cache[rel] = (corpus_root / rel).read_bytes()
            except OSError:
                cache[rel] = None
        data = cache[rel]
        if data is None or hashlib.sha256(data).hexdigest() != row.get("sha256"):
            sa_k = max(row["start_line"], 1) - 1
            sb_k = max(row["end_line"], row["start_line"], 1) - 1
            stale_key = (rel, sa_k, sb_k)
            if stale_key not in stale_seen:
                stale_seen.add(stale_key)
                state["stale"] += 1
            continue
        if rel in state["withdrawn"]:
            state["withdrawn_count"] += 1
            continue
        sa, sb = row["start_line"] - 1, row["end_line"] - 1
        # Check if this semantic chunk overlaps an already-fused item on the same file
        matched = None
        for item in fused:
            if item["rel"] == rel and item["a"] <= sb and sa <= item["b"]:
                matched = item
                break
        if matched is not None:
            sem_valid += 1
            if matched["sem_rank"] is None:
                matched["rrf"] += 1.0 / (RRF_K + sem_rank)
                matched["sem_rank"] = sem_rank
                matched["sem_score"] = score
            elif score > (matched["sem_score"] or -1.0):
                matched["sem_score"] = score
            continue
        h_regs = ctxs[row["root"]]["regs"] if row["root"] in ctxs else plain_regs
        h = _semantic_to_hit(corpus_root, row, ctxs, h_regs, data)
        if h is None:
            continue
        sem_valid += 1
        h["rrf"] = 1.0 / (RRF_K + sem_rank)
        h["lex_rank"] = None
        h["sem_rank"] = sem_rank
        h["sem_score"] = score
        fused.append(h)

    words = shown(terms)
    if not fused:
        return 1, f"no hits for {words}; searched {searched_files} files (hybrid, lexical {lex_source})\n" + release_line(state) + unindexed_line(state)

    fused.sort(key=lambda h: (
        -h["rrf"],
        -(h["sem_score"] if h["sem_score"] is not None else -1.0),
        CLASS_RANK.get(h["cls"].split(":")[0], CLASS_LAST),
        h["rel"].encode("utf-8"),
        h["a"],
    ))

    per, picked = {}, []
    for h in fused:
        if per.get(h["rel"], 0) < PER_FILE:
            per[h["rel"]] = per.get(h["rel"], 0) + 1
            picked.append(h)

    nfiles = len({h["rel"] for h in fused})
    head = (f"find: {len(fused)} hybrid hits ({len(lex_hits)} lexical, {sem_valid} semantic) for {words}"
            f" in {nfiles} files; RRF(k={RRF_K}), at most {PER_FILE} a file; lexical {lex_source}; read only the range a hit"
            f" names, cite path:a-b within its file's lines, and use the indented notes\n")

    head += release_line(state) + unindexed_line(state)
    # Initialize per-root seen tracking + top registry block
    seen_by_root = {}
    reg_blocks = []
    for rname in ("palantir", "anthropic"):
        if rname not in ctxs:
            continue
        ctx = ctxs[rname]
        use(rname)
        reg, ids, names, facts = registry(terms, ctx["regs"], ctx["confs"], ctx["al"])
        if not reg and len(terms) == 1 and len(terms[0]) > 1:
            w_alts = expand(word_terms, aliases(ctx["alias_recs"]))
            w_regs = [pattern(a) for a in w_alts]
            reg, ids, names, facts = registry(word_terms, w_regs, ctx["confs"], ctx["al"])
            ctx["regs"] = w_regs
        if reg:
            reg_blocks.append(reg)
        seen_by_root[rname] = {"conflicts": ids, "pages": set(), "names": names, "facts": facts}

    primary_root = (
        root_name if root_name in ROOTS
        else ("palantir" if "palantir" in ctxs else ("anthropic" if "anthropic" in ctxs else "palantir"))
    )

    def render_checklist(shown_list):
        if primary_root in ctxs:
            use(primary_root)
            ctx = ctxs[primary_root]
            # Merge facts from primary_root + any other structured root
            all_facts = list(seen_by_root[primary_root]["facts"])
            for rk, sv in seen_by_root.items():
                if rk != primary_root:
                    all_facts.extend(sv["facts"])
            return checklist(
                all_facts, shown_list, ctx["confs"], ctx["al"],
                extra_labels=HYBRID_EXTRA_LABELS,
                normalize_writing=(root_name == "all"),
            )
        use("palantir")
        return checklist(
            [], shown_list, [], Aliases([]),
            extra_labels=HYBRID_EXTRA_LABELS,
            normalize_writing=True,
        )

    reg_text = "".join(reg_blocks)
    out = [head, reg_text]
    size = len(head.encode("utf-8")) + len(reg_text.encode("utf-8"))
    n = 0
    shown_hits = []
    for h in picked[:cap]:
        if lex_source == "fts" and h.get("lex_rank") is not None:
            fts_fill(corpus_root, h, ctxs, fts_regs)
        before = {
            rk: {k: list(v) if isinstance(v, list) else set(v) for k, v in sv.items()}
            for rk, sv in seen_by_root.items()
        }
        h_root = h["rel"].split("/", 1)[0]
        if h_root in ctxs:
            use(h_root)
            ctx = ctxs[h_root]
            notes = notes_of(h, ctx["confs"], ctx["changes"], ctx["al"], seen_by_root[h_root], ctx["regs"])
        else:
            notes = []
        b = block(h, notes)
        tail = f"... {len(fused) - n - 1} more hits not shown: add a word, or quote a phrase\n"
        foot = render_checklist(shown_hits + [h])
        if size + sum(len(x.encode("utf-8")) for x in (b, tail, foot)) > LIMIT:
            seen_by_root = before
            break
        out.append(b)
        shown_hits.append(h)
        size += len(b.encode("utf-8"))
        n += 1
    if n < len(fused):
        out.append(f"... {len(fused) - n} more hits not shown: add a word, or quote a phrase\n")
    out.append(render_checklist(shown_hits))
    return 0, "".join(out)


# ---- the offline call: BM25 over the sections of every root (no index, no socket, no process) -------

def root_files(corpus_root, name, manifest=None):
    """The files the offline call reads under one root, as paths from the corpus root, in byte order:
    for palantir and anthropic the files of candidates(); for docs, theory and youtube every *.md but
    the names of NOT_SEARCHED. Leaves the module bound to the root when it is palantir or anthropic."""
    if name in ROOTS:
        use(name)
        return candidates(corpus_root, records(corpus_root)[0] if manifest is None else manifest)
    return _plain_rels(corpus_root, name)


def offline_terms(terms):
    """The terms the offline call ranks by: a word of STOPWORDS dropped, a phrase kept whole."""
    return [t for t in terms if len(t) > 1 or t[0] not in STOPWORDS]


def heading_lines(text, start):
    """[(line index, level, text)] of the headings at or after line `start`, outside fenced code, read
    as outline() reads them; only the lines that can open a fence or a heading are looked at."""
    heads, fence, line_no, pos = [], None, 0, 0
    for m in MARK.finditer(text):
        p = m.start()
        line_no += text.count("\n", pos, p)
        pos = p
        if line_no < start:
            continue
        e = text.find("\n", p)
        line = text[p:] if e < 0 else text[p:e]
        f = FENCE.match(line)
        if fence is None and f:
            fence = f.group(1)[0]
        elif fence is not None and f and f.group(1)[0] == fence:
            fence = None
        elif fence is None:
            h = HEADING.match(line)
            if h:
                heads.append((line_no, len(h.group(1)), h.group(2)))
    return heads


def sections_of(rel, lines, start, heads):
    """(first, end, units): the searched lines [first, end) of a file (a talk's "## Transcript" section,
    else the lines after the front matter) and its units of ranking, each [a, e) of a section (from a
    heading, or the first searched line, to the next heading; a section with no line but its heading
    and blank lines joined to the next one), a section over SPAN lines cut into the fewest pieces of
    near-equal length of at most SPAN lines."""
    first, end = start, len(lines)
    if rel.startswith("palantir/talks/"):
        first = end = 0
        for k, (i, level, title) in enumerate(heads):
            if level == 2 and title == "Transcript":
                first = i + 1
                end = next((j for j, lv, _ in heads[k + 1:] if lv <= 2), len(lines))
                break
    if first >= end:
        return first, end, []
    at = {i for i, _, _ in heads}
    starts = [first] + [i for i in sorted(at) if first < i < end]
    units, merged, pending = [], [], None
    for s, e in zip(starts, starts[1:] + [end]):
        if e < end and not any(lines[j].strip() for j in range(s + 1 if s in at else s, e)):
            pending = s if pending is None else pending
            continue
        merged.append((s if pending is None else pending, e))
        pending = None
    for s, e in merged:
        n = e - s
        size = -(-n // -(-n // SPAN))
        units.extend((a, min(e, a + size)) for a in range(s, e, size))
    return first, end, units


def scan_file(corpus_root, rel, name, rec, dates, regs, lows, needles):
    """(units, words, found) of one file: its number of units of ranking, the number of words of its
    searched lines, and for each unit holding a term a hit with the count of each term (tf), the
    unit's number of words (dl) and the line it is shown by (the first with the most terms, a line
    that is no heading before a heading). lows are
    the patterns of regs without the look-behind and IGNORECASE, matched on the lower-cased lines,
    a match that does not begin a word passed over as the look-behind would."""
    data = (corpus_root / rel).read_bytes()
    text = data.decode("utf-8", errors="replace")
    if "/api/" in rel and name in ROOTS:
        cut = API_BODY.search(text)
        if cut:
            text = text[:cut.start()]
    lines = text.split("\n")
    fm, start = front_matter(lines)
    heads = heading_lines(text, start)
    first, end, units = sections_of(rel, lines, start, heads)
    if not units:
        return 0, 0, []
    body = "\n".join(lines[first:end])
    words = len(body.split())
    low = body.lower()
    present = [k for k, ns in enumerate(needles) if any(n in low for n in ns)]
    if not present:
        return len(units), words, []
    tf, on = {}, {}     # unit index -> {term: count}; line -> the terms on it
    unit_starts = [a for a, _ in units]
    for k in present:
        line_no, pos, at, search = first, 0, 0, lows[k].search
        while True:
            m = search(low, at)
            if m is None:
                break
            p = m.start()
            if p and low[p - 1] in WORD_CHARS:
                at = p + 1
                continue
            at = m.end()
            line_no += low.count("\n", pos, p)
            pos = p
            u = bisect.bisect_right(unit_starts, line_no) - 1
            if u < 0 or line_no + low.count("\n", p, m.end()) >= units[u][1]:
                continue    # a match crossing the end of its unit counts for no unit (R38)
            got = on.get(line_no)
            if got is None:
                on[line_no] = {k}
            else:
                got.add(k)
            got = tf.setdefault(u, {})
            got[k] = got.get(k, 0) + 1
    if not tf:
        return len(units), words, []
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    title = rec.get("title") or fm.get("title") or ""
    in_title = frozenset(k for k in present if regs[k].search(title))
    if name in ROOTS:
        cls, date = class_name(rel), date_of(rel, rec, fm, dates)
    else:
        cls, date = _plain_class_and_date(name, rel, fm)
    head_at, stacks, stack = [], [], ()
    for j, level, h in heads:
        stack = tuple(x for x in stack if x[0] < level) + ((level, h),)
        head_at.append(j)
        stacks.append(" › ".join(x for _, x in stack))
    marked, at = sorted(on), set(head_at)
    found = []
    for u, counts in sorted(tf.items()):
        a, e = units[u]
        b = e - 1
        i = max(marked[bisect.bisect_left(marked, a):bisect.bisect_left(marked, e)],
                key=lambda j: (len(on[j]), j not in at, -j))
        dl = len(" ".join(lines[a:e]).split())
        while a < i and not lines[a].strip():
            a += 1
        while b > i and not lines[b].strip():
            b -= 1
        k = bisect.bisect_right(head_at, i) - 1
        path = stacks[k] if k >= 0 else ""
        found.append({"rel": rel, "a": a, "b": b, "i": i, "tf": counts, "dl": dl, "in_title": in_title,
                      "in_head": [k for k in range(len(regs)) if regs[k].search(path)] if path else [],
                      "on_line": len(on[i]), "cls": cls, "date": date, "count": count,
                      "source": rec.get("source"), "path": path or title or "(no heading)",
                      "line": clip(lines[i], next((m.group(0) for k in sorted(on[i])
                                                   for m in [regs[k].search(lines[i])] if m), ""))})
    return len(units), words, found


def bm25(hits, n_units, n_words, n_terms):
    """Score each hit: BM25 (BM25_K1, BM25_B) of the terms in its unit, document frequency and average
    length over the n_units units read, plus, for each term in the file's title or the unit's heading
    path, its weight (idf) times TITLE_BOOST or HEAD_BOOST."""
    df = [0] * n_terms
    for h in hits:
        for k in h["tf"]:
            df[k] += 1
    n = max(n_units, 1)
    avgdl = max(n_words / n, 1.0)
    idf = [math.log(1 + (n - d + 0.5) / (d + 0.5)) for d in df]
    for h in hits:
        norm = BM25_K1 * (1 - BM25_B + BM25_B * h["dl"] / avgdl)
        s = sum(idf[k] * f * (BM25_K1 + 1) / (f + norm) for k, f in h["tf"].items())
        s += sum(idf[k] * TITLE_BOOST for k in h["in_title"])
        s += sum(idf[k] * HEAD_BOOST for k in h["in_head"])
        h["score"] = round(s, 9)


def offline_rank(h):
    return (-h["score"], CLASS_RANK.get(h["cls"].split(":")[0], CLASS_LAST), h["rel"].encode("utf-8"), h["i"])


FTS_TABLE = "chunk_fts"
FTS_TEXT_WEIGHTS = (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.0, 1.0, 0.0, 0.0)   # path..doc_date UNINDEXED; heading, body only
FTS_WEIGHTS = (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.0, 1.0, 1.0, 1.0)        # path..doc_date UNINDEXED; heading, body, context, questions
FTS_TEXT_BLEND = 0.5
FTS_CTX_BLEND = 1.0
FTS_TITLE_BOOST = 2.0
FTS_TRANSCRIPT_FACTOR = 0.90
RERANK_POOL = 100   # hits of the table that the vectors of the index reorder
RERANK_NEAR = 40    # chunks whose mean vector stands for a term
RERANK_WEIGHT = 2.0
NEWER_SHOWN = 2     # hits of files newer than the release, shown after the ranked ones
NEWER_ROOM = 3000   # bytes the ranked hits leave for them, their notes and their lines of the checklist


def fts_query(alts):
    """The FTS5 query of the terms: each alternative of each term one quoted FTS5 string (a phrase of its
    words; no FTS5 syntax of the caller reaches MATCH), ORed; "" when no term holds a letter or digit."""
    out = []
    for a in alts:
        for words in a:
            s = " ".join(words)
            q = '"' + s.replace('"', '""') + '"'
            if any(ch.isalnum() for ch in s) and q not in out:
                out.append(q)
    return " OR ".join(out)


def fts_open(path):
    """The index at path opened read-only and immutable when it holds the table chunk_fts, else None."""
    p = pathlib.Path(path)
    if not p.is_file():
        return None
    try:
        conn = sqlite3.connect(p.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    except sqlite3.Error:
        return None
    try:
        if conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (FTS_TABLE,)).fetchone():
            return conn
    except sqlite3.Error:
        pass
    conn.close()
    return None


def fts_rank_class(rel, bound):
    """The class R38 orders equal scores by, from the path alone (no file read); bound[0] the root use() holds."""
    name = rel.split("/", 1)[0]
    if name in ROOTS:
        if bound[0] != name:
            use(name)
            bound[0] = name
        return class_name(rel)
    if name in ("docs", "github"):
        return "synthesis" if name == "docs" and rel.rsplit("/", 1)[-1].startswith("00-") else "docs"
    if name == "philschmid":
        return "writing"
    return "theory note" if name == "theory" else "transcript"


def _exact_group_regex(alt):
    """Whole-word/phrase regex for FTS tier counting so prefix matches do not inflate strict_and."""
    parts = [r"\s+".join(re.escape(w) for w in words) for words in alt if words]
    if not parts:
        return None
    return re.compile(r"(?<![0-9A-Za-z_])(?:" + "|".join(parts) + r")(?![0-9A-Za-z_])", re.I)


def fts_search(root, fts_db, alts, names, ctxs, state, regs=(), stale_seen=None, tiered=False, tier_out=None):
    """(hits, files searched) of the rows of chunk_fts in the index at fts_db, ranked by blended text+context
    FTS5 bm25 plus manifest title term boost and 0.90 transcript factor (R41), equal scores by class, then
    path and line; a row under no root of names or of a copy the search leaves out (left_out) is not read, a
    row whose sha256 is not the working file's is dropped and counted stale, one of a withdrawn path dropped
    and counted. When tiered=True, selects strict_and -> relaxed_msm -> relaxed_or_fallback strictly on
    post-eligibility hits (breaking quoted phrases into word groups when the phrase returns 0 hits).
    None when the index holds no chunk_fts or cannot be read (the caller scans)."""
    conn = fts_open(fts_db)
    if conn is None:
        return None
    # Deduplicate equivalent alias groups so aliases never inflate Tier-2 MSM slots.
    dedup_alts, seen_groups = [], set()
    for a in alts:
        gk = frozenset(tuple(w) for w in a)
        if gk and gk not in seen_groups:
            seen_groups.add(gk)
            dedup_alts.append(a)
    query = fts_query(dedup_alts)
    text_w = ", ".join(str(w) for w in FTS_TEXT_WEIGHTS)
    ctx_w = ", ".join(str(w) for w in FTS_WEIGHTS)
    try:
        indexed = dict(conn.execute(f"SELECT DISTINCT path, sha256 FROM {FTS_TABLE}"))
        paths = list(indexed)
        if tiered and dedup_alts:
            rows = conn.execute(
                f"SELECT path, start_line, end_line, sha256, heading,"
                f" bm25({FTS_TABLE}, {text_w}), bm25({FTS_TABLE}, {ctx_w}),"
                f" body, context, questions"
                f" FROM {FTS_TABLE} WHERE {FTS_TABLE} MATCH ?",
                (query,)).fetchall() if query else []
            # If a quoted multi-word phrase returns 0 rows, expand into individual word groups.
            if not rows and any(len(w) > 1 for a in dedup_alts for w in a):
                word_alts, seen_w = [], set()
                for a in dedup_alts:
                    for words in a:
                        for w in words:
                            if any(ch.isalnum() for ch in w) and w not in seen_w:
                                seen_w.add(w)
                                word_alts.append([[w]])
                if word_alts:
                    dedup_alts = word_alts
                    query = fts_query(dedup_alts)
                    rows = conn.execute(
                        f"SELECT path, start_line, end_line, sha256, heading,"
                        f" bm25({FTS_TABLE}, {text_w}), bm25({FTS_TABLE}, {ctx_w}),"
                        f" body, context, questions"
                        f" FROM {FTS_TABLE} WHERE {FTS_TABLE} MATCH ?",
                        (query,)).fetchall() if query else []
        else:
            rows = conn.execute(
                f"SELECT path, start_line, end_line, sha256, heading,"
                f" bm25({FTS_TABLE}, {text_w}), bm25({FTS_TABLE}, {ctx_w})"
                f" FROM {FTS_TABLE} WHERE {FTS_TABLE} MATCH ?",
                (query,)).fetchall() if query else []
    except sqlite3.Error:
        conn.close()
        return None
    finally:
        conn.close()
    state["indexed"] = indexed
    state["theory_unindexed"] = ("theory" in names and (root / "theory").is_dir()
                                 and not any(isinstance(p, str) and p.startswith("theory/") for p in paths))
    keep = {}

    def kept(rel):
        if rel not in keep:
            name = rel.split("/", 1)[0] if isinstance(rel, str) else ""
            keep[rel] = name in names and not (name in ctxs and left_out(ctxs[name]["manifest"].get(rel, {})))
        return keep[rel]
    n_files = sum(1 for p in set(paths) if kept(p))
    bound, classes, title_hits, ranked = [None], {}, {}, []
    group_regs = [r for r in (_exact_group_regex(a) for a in dedup_alts) if r is not None] if tiered else []
    for row_vals in rows:
        rel, a, b, sha, heading, text_bm25, ctx_bm25 = row_vals[:7]
        if not kept(rel) or not isinstance(a, int) or not isinstance(b, int):
            continue
        if rel not in classes:
            classes[rel] = fts_rank_class(rel, bound)
        cls = classes[rel]
        if rel not in title_hits:
            ctx = ctxs.get(rel.split("/", 1)[0])
            title = ctx["manifest"].get(rel, {}).get("title") if ctx else None
            title_hits[rel] = sum(1 for r in regs if r.search(title)) if isinstance(title, str) and title else 0
        score = (FTS_TEXT_BLEND * (-text_bm25) + FTS_CTX_BLEND * (-ctx_bm25)
                 + FTS_TITLE_BOOST * title_hits[rel])
        if cls == "transcript":
            score *= FTS_TRANSCRIPT_FACTOR
        entry = {"rel": rel, "a": max(a, 1) - 1, "b": max(b, a, 1) - 1, "sha256": sha,
                 "heading": heading or "", "cls": cls, "score": score}
        if tiered and len(row_vals) >= 10:
            blob = " ".join(str(x or "") for x in (heading, row_vals[7], row_vals[8], row_vals[9]))
            matched_groups = sum(1 for gr in group_regs if gr.search(blob))
            entry["_matched_groups"] = matched_groups
        ranked.append(((-round(score, 9), CLASS_RANK.get(cls.split(":")[0], CLASS_LAST), rel.encode("utf-8"), a), entry))
    ranked.sort(key=lambda x: x[0])
    digests, eligible = {}, []
    for _, h in ranked:
        rel = h["rel"]
        if rel not in digests:
            try:
                digests[rel] = hashlib.sha256((root / rel).read_bytes()).hexdigest()
            except OSError:
                digests[rel] = None
        if digests[rel] is None or digests[rel] != h["sha256"]:
            stale_key = (rel, h["a"], h["b"])
            if stale_seen is None or stale_key not in stale_seen:
                if stale_seen is not None:
                    stale_seen.add(stale_key)
                state["stale"] += 1
            continue
        if rel in state["withdrawn"]:
            state["withdrawn_count"] += 1
            continue
        eligible.append(h)
    if tiered:
        n_groups = len(dedup_alts)
        msm_min = max(2, math.ceil(0.6 * n_groups)) if n_groups >= 2 else 1
        t1 = [h for h in eligible if h.get("_matched_groups", 0) >= n_groups and n_groups > 0]
        if t1:
            hits, chosen = t1, "strict_and"
        elif msm_min >= 2:
            t2 = [h for h in eligible if h.get("_matched_groups", 0) >= msm_min]
            if t2:
                hits, chosen = t2, "relaxed_msm"
            else:
                hits, chosen = eligible, "relaxed_or_fallback"
        else:
            hits, chosen = eligible, "relaxed_or_fallback"
        for h in hits:
            h.pop("_matched_groups", None)
        if isinstance(tier_out, dict):
            tier_out["tier"] = chosen
        return hits, n_files
    return eligible, n_files


def rerank(fts_db, hits, alts):
    """hits of fts_search(), the first RERANK_POOL reordered by score / best score + RERANK_WEIGHT * likeness.
    The index holds a vector of every chunk; the question has none, and asking for one needs the network. So each
    term stands for the mean vector of the RERANK_NEAR chunks that rank first for it alone, and a hit's likeness is
    its mean cosine with the terms, each weighted by its rarity; all vectors are taken from the mean of about 300
    chunks spread over the index. A hit without a vector (no row of chunks, or zeros) gets the mean likeness of the
    others; an index without vectors keeps the order."""
    def unit(v):
        length = math.sqrt(sumprod(v, v)) or 1.0
        return [x / length for x in v]

    def mean(vectors):
        return [sum(column) / len(vectors) for column in zip(*vectors)]

    def load(where, *args):
        row = conn.execute(f"SELECT embedding FROM chunks WHERE {where}", args).fetchone()
        return struct.unpack(f"{len(row[0]) // size}{code}", row[0]) if row and any(row[0]) else None

    def vector(rel, line):
        if (rel, line) not in cache:
            v = load("path = ? AND start_line = ?", rel, line)
            cache[rel, line] = unit([x - y for x, y in zip(v, center)]) if v else None
        return cache[rel, line]

    sumprod = getattr(math, "sumprod", None) or (lambda a, b: sum(x * y for x, y in zip(a, b)))
    pool, cache, terms = hits[:RERANK_POOL], {}, []
    conn = fts_open(fts_db)
    try:
        code, size = {"float16": ("e", 2), "float32": ("f", 4)}[
            conn.execute("SELECT value FROM meta WHERE key = 'dtype'").fetchone()[0]]
        n, last = conn.execute("SELECT (SELECT count(*) FROM chunks), (SELECT max(id) FROM chunks)").fetchone()
        center = mean([v for i in range(1, last + 1, max(1, last // 300)) if (v := load("id = ?", i))])
        weights = ", ".join(str(w) for w in FTS_WEIGHTS)
        for query in filter(None, (fts_query([a]) for a in alts)):
            found = f"FROM {FTS_TABLE} WHERE {FTS_TABLE} MATCH ?"
            near = [v for row in conn.execute(f"SELECT path, start_line {found} ORDER BY bm25({FTS_TABLE}, {weights})"
                                              f" LIMIT {RERANK_NEAR}", (query,)) if (v := vector(*row))]
            if near:
                df = conn.execute(f"SELECT count(*) {found}", (query,)).fetchone()[0]
                terms.append((math.log(1 + n / df), unit(mean(near))))
        vectors = [vector(h["rel"], h["a"] + 1) for h in pool]
    except (sqlite3.Error, TypeError, KeyError):    # no table of chunks, or none of its rows
        return hits
    finally:
        conn.close()
    likeness = [sum(w * sumprod(v, t) for w, t in terms) / sum(w for w, _ in terms) if v and terms else None
                for v in vectors]
    known = [x for x in likeness if x is not None]
    if not known:
        return hits
    middle, best = sum(known) / len(known), pool[0]["score"]
    for h, x in zip(pool, likeness):
        h["score"] = h["score"] / best + RERANK_WEIGHT * (middle if x is None else x)
    return sorted(pool, key=lambda h: -h["score"]) + hits[RERANK_POOL:]


def fts_fill(root, h, ctxs, regs):
    """Give a row of chunk_fts the members of a hit of the scan: its range is the chunk's stored range,
    its head the chunk's heading, its line the range's first holding a term (else its first non-empty)."""
    rel = h["rel"]
    name = rel.split("/", 1)[0]
    data = (root / rel).read_bytes()
    text = data.decode("utf-8", errors="replace")
    lines = text.split("\n")
    fm, _ = front_matter(lines)
    last = max(len(lines) - 1, 0)
    a = min(h["a"], last)
    b = max(a, min(h["b"], last))
    i = next((j for j in range(a, b + 1) if any(r.search(lines[j]) for r in regs)), None)
    if i is None:
        i = next((j for j in range(a, b + 1) if lines[j].strip()), a)
    m = next((m.group(0) for r in regs for m in [r.search(lines[i])] if m), "")
    ctx = ctxs.get(name)
    rec = ctx["manifest"].get(rel, {}) if ctx else {}
    if name in ROOTS:
        use(name)
        date = date_of(rel, rec, fm, ctx["dates"] if ctx else {})
    else:
        _, date = _plain_class_and_date(name, rel, fm)
    title = rec.get("title") or fm.get("title") or ""
    h.update(a=a, b=b, i=i, count=data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0),
             date=date, source=rec.get("source"), path=h["heading"] or title or "(no heading)",
             on_line=sum(1 for r in regs if r.search(lines[i])), line=clip(lines[i], m),
             tf={k: 1 for k, r in enumerate(regs) if r.search("\n".join(lines[a:b + 1]))})
    return h


def newer_hits(root, names, ctxs, regs, alts, state):
    """(hits, files) of the file scan over the files that the table read by fts_search() does not hold as
    they stand: no row, or a digest that is not the file's line of SHA256SUMS. One hit a file, of the files
    holding at least 0.6 of the terms, ranked among themselves (bm25()): their scores are not those of FTS5."""
    sums = {}
    try:
        for line in (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            sums[line[66:]] = line[:64]
    except (OSError, UnicodeDecodeError):
        pass
    indexed = state["indexed"]
    scanned = state["scanned"] = set()

    def lacking(rel):
        if rel in indexed and sums.get(rel, indexed[rel]) == indexed[rel]:
            return False
        scanned.add(rel)
        return True
    hits, n_files = scan_hits(root, names, ctxs, regs, alts, only=lacking)
    need = math.ceil(0.6 * len(regs))
    best = {}
    for h in sorted(hits, key=offline_rank):
        if len(set(h["tf"]) | h["in_title"] | set(h["in_head"])) >= need:
            best.setdefault(h["rel"], h)
    state["withdrawn_count"] += sum(rel in state["withdrawn"] for rel in best)
    return [h for rel, h in best.items() if rel not in state["withdrawn"]], n_files


def unindexed_line(state):
    """One line when the served table was read and holds no row of theory/, though the tree has the root."""
    return ("theory/: not in the served release, only in the file scan: search it with --scan --root theory\n"
            if state.get("theory_unindexed") else "")


def short_mark(notes):
    tags = []
    for n in notes:
        if n.startswith("conflict "):
            tags.append("conflict " + n.split(" ", 2)[1].rstrip(":"))
            if (m := re.search(r"\(\+(\d+) more conflict", n)):
                tags.append(f"+{m.group(1)} conflict")
        elif n.startswith(("announced:", "published:")):
            tags.append(n.split(":", 1)[0])
    return f" [{'; '.join(dict.fromkeys(tags))}]" if tags else ""


def find(root, terms, cap, state=None, root_name="all", fts_db=None, newer_files=True, show_rows=True):
    """(exit code, output text) of the offline call: the sections of every root named (all: palantir,
    anthropic, docs, theory, youtube, github and philschmid) that hold at least one term, ranked by bm25();
    or, when fts_db names an index holding chunk_fts (the served release whose recipe holds context,
    specs/corpus.md R41), the rows of that table ranked by FTS5 bm25 (fts_search()). A line `search: fts`
    or `search: scan` names the path. newer_files also scans files the release does not hold."""
    state = state if state is not None else release_state()
    names = list(OFFLINE_ROOTS) if root_name == "all" else [root_name]
    ctxs = {}
    for name in names:
        if name in ROOTS and (root / name).is_dir():
            use(name)
            manifest, dates = records(root)
            alias_recs = alias_records(root, manifest)
            ctxs[name] = {"manifest": manifest, "dates": dates, "alias_recs": alias_recs,
                          "confs": conflict_records(root, manifest), "al": Aliases(alias_recs),
                          "changes": Changes(root, manifest)}
    kept = offline_terms(terms)
    groups = aliases([r for c in ctxs.values() for r in c["alias_recs"]])
    raw_alts = expand(kept, groups)
    alts = [a for k, a in enumerate(raw_alts) if a not in raw_alts[:k]]
    regs = [pattern(a) for a in alts]
    got = fts_search(root, fts_db, alts, names, ctxs, state, regs=regs) if fts_db is not None else None
    newer = []
    if got is not None:
        hits, n_files = got
        hits = rerank(fts_db, hits, alts) if len(hits) > 1 else hits
        search, fill = "fts", (lambda h: fts_fill(root, h, ctxs, regs))
        newer, n_newer = newer_hits(root, names, ctxs, regs, alts, state) if newer_files else ([], 0)
        state["theory_unindexed"] = state["theory_unindexed"] and not newer_files    # else just scanned
        n_files += n_newer - sum(rel in state["indexed"] for rel in state.get("scanned", ()))    # each file once
        if newer:
            state["newer"] = f"newer: {len(newer)} of {n_newer} files that the release does not hold match"
        if not hits:
            hits, newer, fill = newer, [], None
    else:
        search, fill = "scan", None
        hits, n_files = scan_hits(root, names, ctxs, regs, alts)
        state["withdrawn_count"] += sum(h["rel"] in state["withdrawn"] for h in hits)
        hits = [h for h in hits if h["rel"] not in state["withdrawn"]]
        hits.sort(key=offline_rank)
    phrase_idx = ([] if len(kept) > 1 and " ".join(w for t in kept for w in t) in groups else
                  [(t, alts.index(raw_alts[k])) for k, t in enumerate(kept) if len(t) > 1 and t not in kept[:k]])
    return offline_output(hits, n_files, terms, kept, regs, ctxs, state, root_name, cap, search, fill, newer,
                          show_rows=show_rows, root=root, phrase_idx=phrase_idx)


def scan_hits(root, names, ctxs, regs, alts, only=None):
    """(hits scored by bm25(), files read) of the file scan of R38 over the roots of names, or over those of
    their files that only() admits."""
    lows = [re.compile("|".join(r"\s+".join(re.escape(w) for w in words) for words in a)) for a in alts]
    needles = [sorted({max(words, key=len) for words in a}) for a in alts]
    hits, n_files, n_units, n_words = [], 0, 0, 0
    for name in names:
        ctx = ctxs.get(name, {"manifest": {}, "dates": {}})
        rels = root_files(root, name, ctx["manifest"]) if name not in ROOTS or name in ctxs else []
        rels = rels if only is None else [r for r in rels if only(r)]
        n_files += len(rels)
        for rel in rels:
            if name in ROOTS:
                use(name)
            u, w, found = scan_file(root, rel, name, ctx["manifest"].get(rel, {}), ctx["dates"], regs, lows,
                                     needles)
            n_units += u
            n_words += w
            hits.extend(found)
    bm25(hits, n_units, n_words, len(regs))
    return hits, n_files


def offline_output(hits, n_files, terms, kept, regs, ctxs, state, root_name, cap, search, fill=None, newer=(),
                   show_rows=True, root=None, phrase_idx=()):
    """(exit code, output text) of the offline call over its ranked hits, in the form of R38; fill gives
    a hit its shown members before it is shown (the rows of chunk_fts); the first NEWER_SHOWN of newer, hits
    of files that the release does not hold (newer_hits()), follow the ranked ones, beyond cap. When
    show_rows is False (the CLI default), the first FULL_HITS hits print their range lines (up to FULL_LINES)
    and remaining hits print one line each, dropping text after the first hit first to stay inside LIMIT."""
    words = shown(terms)
    newer = list(newer)[:NEWER_SHOWN]
    line = f"search: {search}\n" + (state["newer"] + "\n" if state.get("newer") else "") + unindexed_line(state)
    if not hits:
        return 1, f"no hits for {words}; searched {n_files} files\n" + release_line(state) + line
    per, picked = {}, []
    for h in hits:
        if per.get(h["rel"], 0) < PER_FILE:
            per[h["rel"]] = per.get(h["rel"], 0) + 1
            picked.append(h)
    nfiles = len({h["rel"] for h in hits})
    head = (f"find: {len(hits)} hits for {words} in {nfiles} of {n_files} files searched;"
            f" ranked, at most {PER_FILE} a file; read only the range a hit names, cite path:a-b within"
            f" its file's lines, and use the indented notes\n")
    head += release_line(state) + line
    if root_name in ROOTS:
        primary, extra, normal = root_name, (), False
    else:
        primary, extra, normal = next(iter(ctxs), "palantir"), HYBRID_EXTRA_LABELS, True
    confs = [c for ctx in ctxs.values() for c in ctx["confs"]]
    al = Aliases([r for ctx in ctxs.values() for r in ctx["alias_recs"]])
    def hit_notes(h, seen):
        ctx = ctxs.get(h["rel"].split("/", 1)[0])
        if ctx is None:
            return []
        use(h["rel"].split("/", 1)[0])
        return notes_of(h, ctx["confs"], ctx["changes"], ctx["al"], seen, regs)

    def pnote(shown_here):
        seen_k = {i for h in shown_here for i in h["tf"]}
        missed = [t for t, i in phrase_idx if i not in seen_k]
        return f"no hit shown here holds {shown(missed)} as quoted\n" if missed else ""

    if not show_rows:
        picked_hits = picked[:cap]
        if fill is not None:
            for h in picked_hits:
                fill(h)
        full_data = [hit_text_lines(root, h) for h in picked_hits[:FULL_HITS]]
        said = "; {} of them stand last"

        def one_line(h, seen):
            nf = len(seen["facts"])
            notes = hit_notes(h, seen)
            seen["facts"][nf:] = [f for f in seen["facts"][nf:] if f[0] != "alias"]
            return hit_header(h)[:-1] + short_mark(notes) + "\n"

        probe = {"conflicts": set(), "pages": set(), "names": set(), "facts": []}
        full_meta = [(sum(len(f"  {ln}: {txt}\n".encode()) for ln, txt in full_data[k][0]),
                      sum(len(f"    {n}\n".encode()) for n in hit_notes(picked_hits[k], probe)))
                     for k in range(len(full_data))]

        def render(n_ranked, full_flags, n_newer):
            seen = {"conflicts": set(), "pages": set(), "names": set(), "facts": []}
            blocks = [full_block(h, full_data[k][0], full_data[k][1], hit_notes(h, seen))
                      if full_flags[k] else one_line(h, seen) for k, h in enumerate(picked_hits[:n_ranked])]
            shown_newer = newer[:n_newer]
            blocks.extend(one_line(h, seen) for h in shown_newer)
            top = f"\n{state['newer']}{said.format(n_newer)}\n".join(head.rsplit(f"\n{state['newer']}\n", 1)) if newer else head
            dropped = [k for k in range(min(FULL_HITS, n_ranked)) if not full_flags[k]]
            unshown = [c for c in confs if c["id"] not in seen["conflicts"] and all(r.search(conflict_text(c)) for r in regs)]
            tail = "".join(f"conflict {c['id']} (registry): {short(c['fact'], 100)}; current: {short(c['current'], 80)}\n"
                           for c in unshown[:REGISTRY_EACH])
            if len(unshown) > REGISTRY_EACH:
                tail += f"and {len(unshown) - REGISTRY_EACH} more: --rows\n"
            if dropped:
                what = "text and notes" if any(full_meta[k][1] for k in dropped) else "text"
                cut = sum(full_meta[k][0] + full_meta[k][1] for k in dropped)
                tail += f"... hit{'s' if len(dropped) > 1 else ''} {', '.join(str(k + 1) for k in dropped)}: {what} left out ({cut} bytes): --rows\n"
            if n_ranked < len(hits):
                tail += f"... {len(hits) - n_ranked} more hits not shown: add a word, or quote a phrase (--rows for list)\n"
            use(primary)
            foot = checklist(seen["facts"], picked_hits[:n_ranked] + shown_newer, confs, al,
                             extra_labels=extra, normalize_writing=normal, include_qualifiers=False)
            return pnote(picked_hits[:n_ranked] + shown_newer) + top + "".join(blocks) + tail + foot

        n_ranked, n_newer = len(picked_hits), len(newer)
        full_flags = [k < FULL_HITS for k in range(n_ranked)]
        while True:
            text = render(n_ranked, full_flags, n_newer)
            if len(text.encode("utf-8")) <= LIMIT:
                return 0, text
            after_first = next((k for k in range(min(FULL_HITS, n_ranked) - 1, 0, -1) if full_flags[k]), None)
            if after_first is not None:
                full_flags[after_first] = False
            elif n_ranked > 0 and full_flags[0]:
                full_flags[0] = False
            elif n_newer > 0:
                n_newer -= 1
            elif n_ranked > 0:
                n_ranked -= 1
            else:
                return 0, text
    seen = {"conflicts": set(), "pages": set(), "names": set(), "facts": []}
    reg = ""
    for name, ctx in ctxs.items():
        use(name)
        text, ids, shown_names, facts = registry(kept, regs, ctx["confs"], ctx["al"])
        reg += text
        seen["conflicts"] |= ids
        seen["names"] |= shown_names
        seen["facts"] += facts

    def footer(shown_hits):
        use(primary)
        return checklist(seen["facts"], shown_hits, confs, al, extra_labels=extra, normalize_writing=normal)

    out, size, n, shown_hits = [head, reg], len(head.encode("utf-8")) + len(reg.encode("utf-8")), 0, []
    said = "; {} of them stand last"
    size += len(said.format(0)) if newer else 0    # written below, once the number shown is known

    def show(h, keep):
        """Append the block of h with its notes when it, the tail, the checklist and keep bytes fit; else leave all."""
        nonlocal seen, size
        before = {k: list(v) if isinstance(v, list) else set(v) for k, v in seen.items()}
        notes = hit_notes(h, seen)
        b = block(h, notes)
        tail = f"... {len(hits) - n} more hits not shown: add a word, or quote a phrase\n"
        if size + sum(len(x.encode("utf-8")) for x in (b, tail, footer(shown_hits + [h]))) + keep > LIMIT:
            seen = before
            return False
        out.append(b)
        shown_hits.append(h)
        size += len(b.encode("utf-8"))
        return True

    room = len(pnote([]).encode("utf-8")) if phrase_idx else 0
    for h in picked[:cap]:
        if fill is not None:
            fill(h)
        if not show(h, (NEWER_ROOM if newer else 0) + room):
            break
        n += 1
    shown_newer = 0
    for h in newer:
        if not show(h, room):
            break
        shown_newer += 1
    if newer:
        out[0] = f"\n{state['newer']}{said.format(shown_newer)}\n".join(out[0].rsplit(f"\n{state['newer']}\n", 1))
    out[0] = pnote(shown_hits) + out[0]
    if n < len(hits):
        out.append(f"... {len(hits) - n} more hits not shown: add a word, or quote a phrase\n")
    out.append(footer(shown_hits))
    return 0, "".join(out)


_RELEASE_ID = re.compile(r"[0-9a-f]{16}\Z")

def _valid_release_time(value):
    try:
        return isinstance(value, str) and bool(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", value)) and bool(datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ"))
    except ValueError:
        return False

_RECIPE = {'model','dim','dtype','index_schema','builder_sha256'}
_CONTEXT = {'model','prompt_version','rows','context_rows'}

def _recipe_form(r):
    # The recipe of tools/release.py: five keys, or six with the context of tools/build_fts.py.
    if set(r) == _RECIPE:
        return True
    c = r.get('context')
    count = lambda v: type(v) is int and v >= 0
    return (set(r) == _RECIPE | {'context'} and isinstance(c, dict) and set(c) == _CONTEXT
            and isinstance(c['model'], str) and bool(c['model']) and isinstance(c['prompt_version'], str) and bool(c['prompt_version'])
            and count(c['rows']) and count(c['context_rows']) and c['context_rows'] <= c['rows'])

def form(m):
    try:
        return (isinstance(m, dict) and set(m) == {'schema','release_id','corpus_commit','sums_sha256','index','recipe','counts','coverage','eval','parent','built_at','withdrawn'} and m['schema'] == 1
                and isinstance(m['release_id'], str) and bool(_RELEASE_ID.fullmatch(m['release_id']))
                and isinstance(m['corpus_commit'], str) and bool(re.fullmatch('[0-9a-f]{40}', m['corpus_commit']))
                and isinstance(m['sums_sha256'], str) and bool(re.fullmatch('[0-9a-f]{64}', m['sums_sha256']))
                and set(m['index']) == {'file','bytes','sha256'} and m['index']['file'] == 'index.sqlite'
                and isinstance(m['index']['bytes'], int) and m['index']['bytes'] >= 0 and bool(re.fullmatch('[0-9a-f]{64}', m['index']['sha256']))
                and isinstance(m['recipe'], dict) and _recipe_form(m['recipe'])
                and set(m['counts']) == {'files','chunks','by_root','by_class'}
                and set(m['coverage']) == {'stale','unindexed'}
                and all(isinstance(m['coverage'][k], list) and all(isinstance(x, str) for x in m['coverage'][k]) and m['coverage'][k] == sorted(set(m['coverage'][k])) for k in ('stale','unindexed'))
                and (m['eval'] is None or isinstance(m['eval'], dict))
                and (m['parent'] is None or isinstance(m['parent'], str) and bool(_RELEASE_ID.fullmatch(m['parent'])))
                and _valid_release_time(m['built_at']) and isinstance(m['withdrawn'], list)
                and all(isinstance(x, dict) and set(x) == {'item','path','ruling','reason'} and isinstance(x['path'], str) for x in m['withdrawn'])
                and m['withdrawn'] == sorted(m['withdrawn'], key=lambda x: x['path']))
    except (TypeError, KeyError, ValueError):
        return False

def release_state():
    return {"id": None, "built": "-", "withdrawn": set(), "withdrawn_count": 0, "stale": 0, "unreadable": False, "index": None,
            "context": False}

def load_release(directory):
    state = release_state()
    try:
        pointer = json.loads((directory / "current.json").read_text())
    except FileNotFoundError:
        state["unreadable"] = (directory / "current.json").is_symlink()
        return state, None
    except (OSError, ValueError, UnicodeError):
        state["unreadable"] = True
        return state, None
    try:
        ident = pointer["release_id"]
        expiry = pointer["not_after"]
        if (set(pointer) != {"release_id", "previous", "switched_at", "not_after"}
            or not isinstance(ident, str) or not _RELEASE_ID.fullmatch(ident)
            or (pointer["previous"] is not None and (not isinstance(pointer["previous"], str) or not _RELEASE_ID.fullmatch(pointer["previous"])))
            or not _valid_release_time(pointer["switched_at"])
            or (expiry is not None and not _valid_release_time(expiry))):
            raise ValueError("invalid pointer")
        manifest = json.loads((directory / ident / "manifest.json").read_text())
        if not form(manifest) or manifest["release_id"] != ident:
            raise ValueError("invalid manifest")
        state.update(id=ident, built=manifest["built_at"], withdrawn={x["path"] for x in manifest["withdrawn"]},
                     context="context" in manifest["recipe"])
        return state, expiry
    except (OSError, ValueError, UnicodeError, TypeError, KeyError):
        state["unreadable"] = True
        return state, None

def release_line(state):
    if not (state["id"] or state["unreadable"] or state["stale"] or state["withdrawn_count"]):
        return ""
    ident = state["id"] or ("none (current.json unreadable)" if state["unreadable"] else "none")
    line = f"release: {ident} · built {state['built']} · {state['stale']} stale rows dropped · {state['withdrawn_count']} withdrawn hits dropped"
    if state["index"] is not None:
        line += f" · index {state['index']}"
    return line + "\n"

def main(argv, root=ROOT, embed_fn=None, releases=None):
    rows_only = "--rows-only" in argv
    show_rows = "--rows" in argv
    clean_argv = [a for a in argv if a not in ("--rows-only", "--rows")]
    explicit_max = any(a == "--max" or a.startswith("--max=") for a in clean_argv)
    try:
        (terms, cap, name, hybrid, vector_db, project, cli_releases, expired_ok, explicit_db, scan,
         vector_backend, pg_container, pg_db, no_cache, pg_schema, release_id_opt) = parse(clean_argv, corpus_root=root)
    except UsageError as e:
        sys.stderr.write(f"find: {e}\n{USAGE}")
        return 2
    if not show_rows and not explicit_max:
        cap = FULL_HITS + ROW_HITS
    directory = pathlib.Path(cli_releases or releases or os.environ.get("CORPUS_RELEASES") or "/var/lib/agent-platform/corpus-releases")
    state, expiry = load_release(directory)
    expired = bool(expiry and datetime.datetime.now(datetime.timezone.utc) > datetime.datetime.strptime(expiry, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc))
    warning = ""
    if expired:
        if expired_ok:
            warning = f"find: release {state['id']} expired {expiry}; sync the release or pass --expired-ok\n"
        else:
            warning = f"find: ranking by scan because release {state['id']} expired {expiry}; sync the release\n"
            hybrid = False
            scan = True
    if state["id"] and hybrid and vector_backend == "sqlite":
        if explicit_db:
            state["index"] = str(vector_db)
        else:
            vector_db = directory / state["id"] / "index.sqlite"
    immutable_index = bool(hybrid and vector_backend == "sqlite"
                           and pathlib.Path(vector_db).resolve().is_relative_to(directory.resolve()))
    global LIMIT
    original_limit = LIMIT
    LIMIT -= len(warning.encode("utf-8"))
    if hybrid:
        try:
            chosen_backend = (SqliteNumpyBackend(vector_db, immutable=True)
                              if immutable_index else vector_backend)
            fts_db = directory / state["id"] / "index.sqlite" if state["id"] and state["context"] else None
            code, text = find_hybrid(root, terms, cap, root_name=name, vector_db=vector_db,
                                     project=project, embed_fn=embed_fn, state=state,
                                     backend=chosen_backend,
                                     pg_container=pg_container, pg_db=pg_db, fts_db=fts_db,
                                     no_cache=no_cache, pg_schema=pg_schema, release_id=release_id_opt)
        except (FileNotFoundError, RuntimeError, ValueError, sqlite3.Error, OSError) as e:
            LIMIT = original_limit
            sys.stderr.write(f"find: {e}\n")
            return 2
    else:
        # the served release's index, when its recipe holds context, is read for chunk_fts (R41); else, or
        # with --scan, the file scan of R38
        fts_db = directory / state["id"] / "index.sqlite" if state["id"] and state["context"] and not scan else None
        base_state = dict(state, withdrawn=set(state["withdrawn"]))
        try:
            code, text = find(root, terms, cap, state=state, root_name=name, fts_db=fts_db,
                              newer_files=not rows_only, show_rows=show_rows)
            if code == 1 and (phrases := [t for t in terms if len(t) > 1]):
                word_terms = [[w] for t in terms for w in t]
                if offline_terms(word_terms):
                    note = f"no hit for {shown(phrases)} as quoted; searched its words instead\n"
                    LIMIT -= len(note.encode("utf-8"))
                    code, text = find(root, word_terms, cap, state=base_state, root_name=name,
                                      fts_db=fts_db, newer_files=not rows_only, show_rows=show_rows)
                    text = note + text
        except OSError as e:
            LIMIT = original_limit
            sys.stderr.write(f"find: {e}\n")
            return 2
    LIMIT = original_limit
    sys.stdout.buffer.write((warning + text).encode("utf-8"))
    sys.stdout.flush()
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
