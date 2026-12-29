"""Score the retrieval call of tools/find.py on a gold set of questions (specs/corpus.md R20).

  python3 -I -B tools/eval_retrieval.py [--gold F] [--mode lexical|scan|hybrid|hybrid-pg] [--max N]
                                        [--vector-db PATH] [--pg-container NAME] [--pg-db NAME]
                                        [--releases DIR] [--sealed] [--out F]

The gold set (default ci/gold/retrieval.jsonl) holds one object a line:
{id, question, deciding: [{path, lines: [a, b]}], class, from}. `class` is documentation, blog or
transcript; a row whose range lies under youtube/ is a transcript, its deciding entries are
supporting and are scored apart.

A question becomes the arguments of tools/find.py as its words (runs of [a-z0-9]+ after
lower-casing) minus STOP, each word one argument. The harness loads tools/find.py with importlib
and calls its main() in-process, standard output captured:

  lexical  one call of the offline default, no --root: one BM25 ranking over every root it searches
           (find.OFFLINE_ROOTS: palantir, anthropic, docs, theory, youtube), no network, no process; the rows of
           the served release's chunk_fts when its recipe holds context (specs/corpus.md R41), else the
           file scan
  scan     the same call with --scan: the file scan of R38 whatever the release, so both rankings of one
           release are scored side by side
  hybrid     one call with --hybrid (all roots) and the query embedded by Vertex AI; refused with
             exit 3 `no_credential` without an application-default credentials file and gcloud on
             PATH, never run offline in its place
  hybrid-pg  one call with --hybrid --vector-backend pg (and optional --pg-container, --pg-db),
             requiring credentials as hybrid does (exit 3 `no_credential`), reporting
             "vector_db": "pg:<pg_db>"

The list a call returns is cut at --max (default 10). A hit is a returned range in the same file
as a deciding entry whose lines share at least one line with the deciding lines. It prints one JSON
object with sorted keys:

  {mode, vector_db, n, searched, hit_at: {"3","5","10"}, by_class: {<class>: {n, hit_at}},
   median_seconds, misses: [id], unsearched: [id]}

`n` is the number of gold rows, `searched` the rows scored; hit_at is a fraction (3 decimals) of the
searched rows of the classes documentation and blog, `by_class.<class>.n` the searched rows of that
class and its hit_at over them; transcript rows are in by_class.transcript only. A row none of
whose deciding paths the call can return (lexical and scan: not in the files the offline call reads
under its roots, or below the JSON body of an API page; hybrid: not under a root of find.HYBRID_ROOTS) is in `unsearched`, never
in `misses`. Exit 0; 2 on a bad gold row, a range a call returns that does not resolve in the
working copy, or a call of find.py that ends in an error (never counted a miss); 3 on no_credential;
4 on an expired served release.
Python 3, standard library only.
"""
import hashlib
import contextlib
import importlib.util
import io
import json
import math
import os
import pathlib
import re
import shutil
import statistics
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIND = pathlib.Path(__file__).resolve().parent / "find.py"
GOLD = "ci/gold/retrieval.jsonl"
CLASSES = ("documentation", "blog", "transcript")
SCORED = ("documentation", "blog")
KS = (3, 5, 10)
DEFAULT_MAX = 10
RUN = 4
ADC = pathlib.Path(".config/gcloud/application_default_credentials.json")
ADC_ROOT = pathlib.Path("/root") / ADC
WORD = re.compile(r"[a-z0-9]+")
HIT_LINE = re.compile(r"(\S.*?):([0-9]+)-([0-9]+) · ([0-9]+) lines · ")
STRATA = ("general", "first_proof", "identifier", "stale", "conflict", "slide")
KEYS = {"id", "question", "deciding", "class", "from"}
USAGE = ("usage: python3 -I -B tools/eval_retrieval.py [--gold F] [--mode lexical|scan|hybrid|hybrid-pg]"
         " [--max N] [--vector-db PATH] [--pg-container NAME] [--pg-db NAME]"
         " [--releases DIR] [--sealed] [--no-cache] [--cold-process] [--out F]\n")
STOP = frozenset((
    "a an the and or but nor so yet of to in on at by for from with without into onto over under about after before between during through while"
    " as is are was were be been being am do does did done doing have has had having it its this that"
    " these those there their they them he she his her we our us you your i me my what which who whom"
    " whose when where why how if then than can could should would will shall may might must not no"
    " also just very more most some any each every".split()))


class Failure(Exception):
    """A run that ends with `code` and the message on standard error."""

    def __init__(self, message, code=2):
        super().__init__(message)
        self.code = code


def words(text):
    return WORD.findall(text.lower())


def arguments(question):
    return [w for w in words(question) if w not in STOP]


def shared_run(question, text):
    """The first run of RUN consecutive words of the question found in order in the text, else None."""
    q, t = words(question), words(text)
    if len(q) < RUN:
        return None
    grams = {tuple(t[i:i + RUN]) for i in range(len(t) - RUN + 1)}
    for i in range(len(q) - RUN + 1):
        if tuple(q[i:i + RUN]) in grams:
            return " ".join(q[i:i + RUN])
    return None


def line_count(data):
    """The number of lines of a file as tools/find.py counts them."""
    return data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)


def resolve(root, path, a, b):
    """The file's bytes when path:a-b names an existing file and lines inside it; else a reason."""
    p = pathlib.PurePosixPath(path)
    if not path or p.is_absolute() or ".." in p.parts:
        return None, "the path leaves the tree"
    f = root / path
    if not f.is_file():
        return None, "no such file"
    data = f.read_bytes()
    n = line_count(data)
    if not 1 <= a <= b <= n:
        return None, f"lines outside the file ({n} lines)"
    return data, None


def load_find():
    spec = importlib.util.spec_from_file_location("corpus_find", FIND)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lines_text(data, a, b):
    return "\n".join(data.decode("utf-8", errors="replace").split("\n")[a - 1:b])


class GoldRow(dict):
    pass


def read_gold(root, gold, sealed=False):
    """The validated rows of the gold file; Failure on the first bad one."""
    try:
        text = pathlib.Path(gold).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise Failure(f"gold file {gold}: {e.__class__.__name__}")
    rows, seen = [], set()
    for number, raw in enumerate(text.splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except ValueError:
            raise Failure(f"bad gold row at line {number}: not JSON")
        ident = row.get("id") if isinstance(row, dict) else None
        name = f"line {number}" if sealed else (ident if isinstance(ident, str) and ident else f"line {number}")

        def bad(reason):
            return Failure(f"bad gold row {name}" if sealed else f"bad gold row {name}: {reason}")

        if not isinstance(row, dict) or not (KEYS <= set(row) <= KEYS | {"stratum"}):
            raise bad(f"keys must be exactly {', '.join(sorted(KEYS))}")
        if not isinstance(ident, str) or not ident:
            raise bad("id must be a non-empty string")
        if ident in seen:
            raise bad("id used twice")
        seen.add(ident)
        if row.get("stratum", "general") not in STRATA:
            raise bad("invalid stratum")
        if not isinstance(row["question"], str) or not isinstance(row["from"], str) or not row["from"].strip():
            raise bad("question and from must be strings, from not empty")
        if row["class"] not in CLASSES:
            raise bad(f"class must be one of {', '.join(CLASSES)}")
        if not arguments(row["question"]):
            raise bad("the question has no word left after the stop list")
        dec = row["deciding"]
        if not isinstance(dec, list) or not dec:
            raise bad("deciding must be a non-empty list")
        for d in dec:
            ok = (isinstance(d, dict) and set(d) == {"path", "lines"} and isinstance(d["path"], str)
                  and isinstance(d["lines"], list) and len(d["lines"]) == 2
                  and all(type(x) is int for x in d["lines"]))
            if not ok:
                raise bad("each deciding entry is {path, lines: [a, b]}")
            a, b = d["lines"]
            data, why = resolve(root, d["path"], a, b)
            if why:
                raise bad(f"{d['path']}:{a}-{b}: {why}")
            run = shared_run(row["question"], lines_text(data, a, b))
            if run and row.get("stratum") != "identifier":
                raise bad(f"the question shares the four words \"{run}\" with {d['path']}:{a}-{b}")
            if d["path"].startswith("youtube/") and row["class"] != "transcript":
                raise bad("a row under youtube/ is class transcript")
        row = GoldRow(row)
        row.line = number
        rows.append(row)
    return rows


def offline_files(find, root):
    """{path: lines a call can return from it (a count; None for every line)} over the roots the
    offline call of find searches (find.OFFLINE_ROOTS)."""
    out = {}
    for name in find.OFFLINE_ROOTS:
        for rel in find.root_files(root, name):
            limit = None
            if "/api/" in rel and name in find.ROOTS:
                text = (root / rel).read_bytes().decode("utf-8", errors="replace")
                cut = find.API_BODY.search(text)
                if cut:
                    limit = text[:cut.start()].count("\n") + 1
            out[rel] = limit
    return out


def searchable(find, mode, root, rows):
    """The ids of the rows with a deciding entry the call can return."""
    if mode in ("hybrid", "hybrid-pg"):
        roots = set(find.HYBRID_ROOTS)
        return {r["id"] for r in rows if any(d["path"].split("/", 1)[0] in roots for d in r["deciding"])}
    files = offline_files(find, root)
    return {r["id"] for r in rows if any(
        d["path"] in files and (files[d["path"]] is None or d["lines"][0] <= files[d["path"]])
        for d in r["deciding"])}


def call(find, argv, root, embed_fn, row, releases, sealed):
    """(exit code, standard output) of find.main; Failure naming the question when it ends in an error."""
    buf = io.BytesIO()
    out, err = io.TextIOWrapper(buf, encoding="utf-8"), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = find.main(argv, root=root, embed_fn=embed_fn, releases=releases)
        out.flush()
    except Exception as e:
        if sealed:
            raise Failure(f"find.py failed on line {row.line}")
        raise Failure(f"find.py failed on {row['id']} ({row['question']!r}): {e.__class__.__name__}: "
                      f"{str(e)[:200]}")
    if code not in (0, 1):
        if sealed:
            raise Failure(f"find.py exit {code} on line {row.line}")
        why = next((s.strip() for s in err.getvalue().splitlines() if s.strip()), "no message")
        raise Failure(f"find.py exit {code} on {row['id']} ({row['question']!r}): {why[:200]}")
    return code, buf.getvalue().decode("utf-8", errors="replace")


def ranges(text, root, row, sealed):
    """[(path, a, b)] in the order a find.py output names them; Failure on one that does not resolve."""
    out = []
    for line in text.split("\n"):
        m = HIT_LINE.match(line)
        if not m:
            continue
        path, a, b = m.group(1), int(m.group(2)), int(m.group(3))
        _, why = resolve(root, path, a, b)
        if why:
            if sealed:
                raise Failure(f"returned range does not resolve for line {row.line}")
            raise Failure(f"the range {path}:{a}-{b} returned for {row['id']} ({row['question']!r}) does not"
                          f" resolve: {why}")
        out.append((path, a, b))
    return out


def first_hit(returned, row):
    """The 1-based rank of the first returned range that overlaps a deciding entry, else None."""
    for rank, (path, a, b) in enumerate(returned, 1):
        for d in row["deciding"]:
            if d["path"] == path and max(a, d["lines"][0]) <= min(b, d["lines"][1]):
                return rank
    return None


def fractions(ranks):
    n = len(ranks)
    return {str(k): (round(sum(1 for r in ranks if r is not None and r <= k) / n, 3) if n else None)
            for k in KS}


def hit_counts(ranks):
    return {str(k): sum(1 for r in ranks if r is not None and r <= k) for k in KS}


def percentile(values, q):
    """Nearest-rank percentile over a non-empty list of floats."""
    if not values:
        return None
    ordered = sorted(values)
    idx = max(0, min(len(ordered) - 1, math.ceil(q * len(ordered)) - 1))
    return round(ordered[idx], 3)


def git_head_commit(root):
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=5, check=True,
        )
        return proc.stdout.strip() or None
    except (subprocess.SubprocessError, OSError):
        return None


def search(find, mode, row, cap, vector_db, root, embed_fn, releases, sealed,
           pg_container=None, pg_db=None, no_cache=False, cold_process=False):
    """The ranges one question gets back, cut at cap."""
    args = arguments(row["question"])
    if mode == "hybrid":
        argv = args + ["--hybrid", "--max", str(cap)] + (["--vector-db", vector_db] if vector_db else [])
        if no_cache:
            argv.append("--no-cache")
    elif mode == "hybrid-pg":
        argv = args + ["--hybrid", "--vector-backend", "pg", "--max", str(cap)]
        if pg_container:
            argv += ["--pg-container", pg_container]
        if pg_db:
            argv += ["--pg-db", pg_db]
        if no_cache:
            argv.append("--no-cache")
    else:
        # --rows-only: the release is judged, not the files that it lacks (specs/corpus.md R41)
        argv = args + (["--scan"] if mode == "scan" else ["--rows-only"]) + ["--max", str(cap)]
    if cold_process:
        if releases is not None:
            argv = argv + ["--releases", str(releases)]
        try:
            proc = subprocess.run(
                [sys.executable, "-I", "-B", str(FIND)] + argv,
                cwd=str(root), capture_output=True, text=True, timeout=120, check=False,
            )
        except (subprocess.SubprocessError, OSError, UnicodeDecodeError) as exc:
            if sealed:
                raise Failure(f"find.py subprocess failed ({exc.__class__.__name__}) on line {row.line}")
            raise Failure(f"find.py subprocess failed on {row['id']}: {exc.__class__.__name__}")
        if proc.returncode not in (0, 1):
            if sealed:
                raise Failure(f"find.py exit {proc.returncode} on line {row.line}")
            why = next((s.strip() for s in proc.stderr.splitlines() if s.strip()), "no message")
            raise Failure(f"find.py exit {proc.returncode} on {row['id']}: {why[:200]}")
        return ranges(proc.stdout, root, row, sealed)[:cap]
    return ranges(call(find, argv, root, embed_fn, row, releases, sealed)[1], root, row, sealed)[:cap]


def _is_authorized_user_adc(path):
    try:
        cred = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return (isinstance(cred, dict) and cred.get("type") == "authorized_user"
            and all(isinstance(cred.get(k), str) and cred.get(k) for k in ("client_id", "client_secret", "refresh_token")))


def credential_present():
    env_cred = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "").strip()
    if env_cred:
        p = pathlib.Path(env_cred)
        if p.is_file() and _is_authorized_user_adc(p):
            return True
    home = os.environ.get("HOME")
    files = ([pathlib.Path(home) / ADC] if home else []) + [ADC_ROOT]
    existing = [f for f in files if f.is_file()]
    if not existing:
        return False
    if any(_is_authorized_user_adc(f) for f in existing):
        return True
    return shutil.which("gcloud") is not None


def evaluate(find, rows, mode, cap, vector_db, root, embed_fn, releases, sealed=False,
             pg_container=None, pg_db=None, no_cache=False, cold_process=False):
    state, expiry = find.load_release(releases)
    if expiry and find.datetime.datetime.now(find.datetime.timezone.utc) > find.datetime.datetime.strptime(
            expiry, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=find.datetime.timezone.utc):
        raise Failure(f"release_expired: {state['id']} expired {expiry}", 4)
    authority = {"rows": 0, "transcript_first": 0}
    ok = searchable(find, mode, root, rows)
    unsearched = [r["id"] for r in rows if r["id"] not in ok]
    ranks, seconds = {}, []
    for row in rows:
        if row["id"] not in ok:
            continue
        t0 = time.perf_counter()
        if no_cache or cold_process or mode == "hybrid-pg":
            returned = search(find, mode, row, cap, vector_db, root, embed_fn, releases, sealed,
                              pg_container=pg_container, pg_db=pg_db,
                              no_cache=no_cache, cold_process=cold_process)
        else:
            returned = search(find, mode, row, cap, vector_db, root, embed_fn, releases, sealed)
        seconds.append(time.perf_counter() - t0)
        ranks[row["id"]] = first_hit(returned, row)
        if row["class"] in SCORED:
            authority["rows"] += 1
            if returned and returned[0][0].startswith(("youtube/", "palantir/talks/")):
                authority["transcript_first"] += 1
    by_class = {}
    by_class_hit_counts = {}
    for c in CLASSES:
        rs = [ranks[r["id"]] for r in rows if r["class"] == c and r["id"] in ranks]
        by_class[c] = {"n": len(rs), "hit_at": fractions(rs)}
        by_class_hit_counts[c] = {"n": len(rs), "hit_counts": hit_counts(rs)}
    scored = [r for r in rows if r["class"] in SCORED and r["id"] in ranks]
    scored_ranks = [ranks[r["id"]] for r in scored]
    scored_ids = sorted(r["id"] for r in scored)
    by_stratum = {}
    for stratum in STRATA:
        members = [r for r in rows if r.get("stratum", "general") == stratum]
        if members:
            rs = [ranks[r["id"]] for r in members if r["id"] in ranks and
                  (r["class"] in SCORED or (stratum == "slide" and r["class"] == "transcript"))]
            by_stratum[stratum] = {"n": len(rs), "hit_at": fractions(rs)}
    if mode == "hybrid-pg":
        reported_db = f"pg:{pg_db or find.DEFAULT_PG_DB}"
    elif mode == "hybrid":
        reported_db = vector_db or (str(releases / state["id"] / "index.sqlite") if state["id"] else find.DEFAULT_VECTOR_DB)
    else:
        reported_db = None
    return {
        "by_stratum": by_stratum, "authority": authority, "release": state["id"],
        "corpus_commit": git_head_commit(root),
        "mode": mode,
        "vector_db": reported_db,
        "no_cache": bool(no_cache),
        "cold_process": bool(cold_process),
        "n": len(rows),
        "searched": len(ranks),
        "scored_n": len(scored),
        "scored_query_ids_sha256": hashlib.sha256("\n".join(scored_ids).encode("utf-8")).hexdigest(),
        "hit_counts": hit_counts(scored_ranks),
        "hit_at": fractions(scored_ranks),
        "by_class": by_class,
        "by_class_hit_counts": by_class_hit_counts,
        "median_seconds": round(statistics.median(seconds), 3) if seconds else None,
        "p50_seconds": percentile(seconds, 0.50),
        "p95_seconds": percentile(seconds, 0.95),
        "misses": [r["id"] for r in scored if ranks[r["id"]] is None or ranks[r["id"]] > 10],
        "unsearched": unsearched,
    }


def parse(argv):
    opts = {"gold": None, "mode": "lexical", "max": DEFAULT_MAX, "vector_db": None,
            "pg_container": None, "pg_db": None, "out": None, "releases": None, "sealed": False,
            "no_cache": False, "cold_process": False}
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--sealed":
            opts["sealed"] = True
            continue
        if a == "--no-cache":
            opts["no_cache"] = True
            continue
        if a == "--cold-process":
            opts["cold_process"] = True
            continue
        name, eq, value = a.partition("=")
        if name not in ("--gold", "--mode", "--max", "--vector-db", "--pg-container", "--pg-db", "--out", "--releases"):
            raise Failure(f"unknown argument {a}\n{USAGE}")
        if not eq:
            if not args:
                raise Failure(f"{name} requires a value\n{USAGE}")
            value = args.pop(0)
        key = name[2:].replace("-", "_")
        if key == "mode" and value not in ("lexical", "scan", "hybrid", "hybrid-pg"):
            raise Failure(f"--mode wants lexical, scan, hybrid or hybrid-pg, not {value!r}\n{USAGE}")
        if key == "max":
            if not value.isdigit() or int(value) < 1:
                raise Failure(f"--max wants a positive whole number, not {value!r}\n{USAGE}")
            value = int(value)
        opts[key] = value
    if opts["vector_db"] and opts["mode"] != "hybrid":
        raise Failure(f"--vector-db is read only by --mode hybrid\n{USAGE}")
    if (opts["pg_container"] or opts["pg_db"]) and opts["mode"] != "hybrid-pg":
        raise Failure(f"--pg-container and --pg-db are read only by --mode hybrid-pg\n{USAGE}")
    return opts


def run(argv, root, embed_fn):
    opts = parse(argv)
    if opts["mode"] in ("hybrid", "hybrid-pg") and embed_fn is None and not credential_present():
        raise Failure(f"no_credential: --mode {opts['mode']} needs an application-default credentials file and gcloud"
                      " on PATH; it never falls back to the offline call", 3)
    gold = pathlib.Path(opts["gold"] or root / GOLD)
    rows = read_gold(root, gold, opts["sealed"])
    releases = pathlib.Path(opts["releases"] or os.environ.get("CORPUS_RELEASES") or "/var/lib/agent-platform/corpus-releases")
    result = evaluate(load_find(), rows, opts["mode"], opts["max"], opts["vector_db"], root, embed_fn,
                      releases, opts["sealed"], pg_container=opts["pg_container"], pg_db=opts["pg_db"],
                      no_cache=opts["no_cache"], cold_process=opts["cold_process"])
    result["gold_sha256"] = hashlib.sha256(gold.read_bytes()).hexdigest()
    if opts["sealed"]:
        result["misses"] = len(result["misses"])
        result["unsearched"] = len(result["unsearched"])
    text = json.dumps(result, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
    if opts["out"]:
        pathlib.Path(opts["out"]).write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


def main(argv, root=ROOT, embed_fn=None):
    """Exit code; `root` is the working copy, `embed_fn` the query embedder of find.main (tests)."""
    try:
        return run(argv, pathlib.Path(root), embed_fn)
    except Failure as e:
        sys.stderr.write(f"eval_retrieval: {e}\n")
        return e.code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
