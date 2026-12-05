"""The shared parts of the refresh of a root of this corpus (specs/refresh.md, designs/refresh.md).

A source module (palantir_docs.py, palantir_blog.py, palantir_talks.py, anthropic.py, youtube.py beside
this file) says how its publisher lists, serves and converts its pages; this module runs the steps
for it: discover, diff, fetch, convert, apply. Everything a step reads from the network or makes is
kept in the cache directory given on the command line (outside the repository), under
<cache>/<source>/, so that a step can be run again, alone, and gives the same output from the same
cache. A file already in the cache is not fetched again: a new refresh starts with a new cache.

Python 3, standard library only; pages are fetched by curl (a subprocess), one request a second per
host at most, robots.txt read first, with a generic User-Agent and no cookie or credential.
"""
import datetime
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.robotparser

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
USER_AGENT = "corpus-refresh/1 (refresh of a public reference corpus; robots.txt respected; 1 request/s)"
PAUSE = 1.0  # seconds between two requests to one host
TIMEOUT = 60
SHOW = 10  # URLs shown per state in a delta report

# the states of a URL after the diff, in the order a report prints them
STATES = ("new", "changed", "unchanged", "recheck", "uncopied", "removed", "unlisted", "excluded", "failed")
FETCHED = ("new", "uncopied", "recheck")  # the states whose page the fetch step fetches, in this order


def load(name, path=None):
    """The module tools/refresh/<name>.py (or the file path), loaded once by path (python -I adds no
    directory of this repository to sys.path)."""
    key = "corpus_refresh_" + name
    if key in sys.modules:
        return sys.modules[key]
    spec = importlib.util.spec_from_file_location(key, path or HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[key] = module
    spec.loader.exec_module(module)
    return module


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def today():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_jsonl(path):
    path = pathlib.Path(path)
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def dump_jsonl(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def write_jsonl(path, rows):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dump_jsonl(rows), encoding="utf-8")


def body_of(data):
    """The bytes after the closing --- line of a leading front matter; the whole bytes without one."""
    if not data.startswith(b"---\n"):
        return data
    end = data.find(b"\n---\n", 3)
    return data[end + 5:] if end >= 0 else data


def front_matter(data):
    """The top-level key: value pairs of a leading front matter (values as written, a JSON string read)."""
    out = {}
    if not data.startswith(b"---\n"):
        return out
    end = data.find(b"\n---\n", 3)
    for line in data[4:end if end >= 0 else 0].decode("utf-8", "replace").split("\n"):
        key, sep, value = line.partition(": ")
        if sep and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            value = value.strip()
            if value.startswith('"'):
                try:
                    value = json.loads(value)
                except ValueError:
                    pass
            out[key] = None if value == "null" else value
    return out


def sitemap_urls(data):
    """(loc, lastmod or None) of each <url> of a sitemap, in its order."""
    text = data.decode("utf-8", "replace")
    out = []
    for block in re.findall(r"<url>(.*?)</url>", text, re.S):
        loc = re.search(r"<loc>\s*(.*?)\s*</loc>", block, re.S)
        mod = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", block, re.S)
        if loc:
            out.append((loc.group(1).replace("&amp;", "&"), mod.group(1)[:10] if mod else None))
    return out


class Http:
    """GET into a file of the cache, politely: robots.txt of the host first (a 4xx robots.txt allows
    all, an unreachable one allows nothing), PAUSE seconds between two requests to one host, the
    generic USER_AGENT, no cookie. A file already in the cache is not fetched again. get may be given
    (tests): a function url -> (status, final url, content type, body bytes)."""

    def __init__(self, cache, get=None, pause=PAUSE, offline=False, log=None):
        self.cache = pathlib.Path(cache)
        self.get_raw = get or curl_get
        self.pause = pause if get is None else 0
        self.offline = offline
        self.last = {}
        self.robots = {}
        self.requests = 0
        self.log = log or (lambda *a: None)

    def wait(self, host):
        gap = self.pause - (time.monotonic() - self.last.get(host, -1e9))
        if gap > 0:
            time.sleep(gap)
        self.last[host] = time.monotonic()

    def allowed(self, url):
        u = urllib.parse.urlsplit(url)
        host = u.netloc
        if host not in self.robots:
            meta = self.fetch(f"{u.scheme}://{host}/robots.txt", self.cache / "robots" / f"{host}.txt", robots=True)
            parser = urllib.robotparser.RobotFileParser()
            if meta is None or meta["status"] is None or meta["status"] >= 500:
                parser.disallow_all = True
            elif meta["status"] >= 400:
                parser.allow_all = True
            else:
                parser.parse((self.cache / "robots" / f"{host}.txt").read_text("utf-8", "replace").splitlines())
            self.robots[host] = parser
        return self.robots[host].can_fetch(USER_AGENT, url)

    def fetch(self, url, dest, robots=False):
        """The meta record {url, status, final, content_type, bytes, sha256, fetched_at} of dest, fetched
        now unless it is in the cache (an answer of any status is kept); None when offline and not
        cached; status null and a reason when robots.txt refuses it or no answer came."""
        dest = pathlib.Path(dest)
        meta_path = dest.with_name(dest.name + ".meta.json")
        if meta_path.is_file():
            return json.loads(meta_path.read_text(encoding="utf-8"))
        if self.offline:
            return None
        if not robots and not self.allowed(url):
            return {"url": url, "status": None, "reason": "robots.txt disallows"}
        host = urllib.parse.urlsplit(url).netloc
        self.wait(host)
        self.requests += 1
        try:
            status, final, ctype, body = self.get_raw(url)
        except (OSError, ValueError) as e:
            status, final, ctype, body = None, url, "", b""
            self.log(f"fetch failed {url}: {type(e).__name__}")
        meta = {"url": url, "status": status, "final": final, "content_type": ctype, "bytes": len(body),
                "sha256": sha256(body), "fetched_at": now()}
        if status is None:  # no answer (a network failure): not kept, so a later run asks again
            meta["reason"] = "no answer"
            return meta
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(body)
        meta_path.write_text(json.dumps(meta, ensure_ascii=False) + "\n", encoding="utf-8")
        return meta


def curl_get(url):
    """(status, final url, content type, body) of a GET by curl, redirects followed, compressed."""
    fd, tmp = tempfile.mkstemp(prefix="corpus-refresh-")
    os.close(fd)
    try:
        done = subprocess.run(
            ["curl", "-sS", "-L", "--compressed", "--max-time", str(TIMEOUT), "-A", USER_AGENT,
             "-H", "Accept-Language: en", "-o", tmp, "-w", "%{http_code}\t%{url_effective}\t%{content_type}", url],
            capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=TIMEOUT + 30)
        parts = (done.stdout.split("\t") + ["", "", ""])[:3]
        status = int(parts[0]) if parts[0].isdigit() and parts[0] != "000" else None
        body = pathlib.Path(tmp).read_bytes()
        return status, parts[1] or url, parts[2], body
    finally:
        pathlib.Path(tmp).unlink(missing_ok=True)


class Ctx:
    """One run of the steps of a source: the repository, the source's cache directory, the date of the
    copies, the HTTP client and the options."""

    def __init__(self, source, repo, cache, *, http=None, date=None, dry_run=False, limit=None,
                 recheck=None, show=SHOW, out=None, options=None):
        self.source = source
        self.repo = pathlib.Path(repo)
        self.dir = pathlib.Path(cache) / source.NAME
        self.http = http or Http(pathlib.Path(cache) / "http")
        self.date = date or today()
        self.dry_run = dry_run
        self.limit = limit
        self.recheck = source.RECHECK if recheck is None else recheck
        self.show = show
        self.lines = []
        self.out = out or (lambda line: (self.lines.append(line), print(line, flush=True)))
        self.options = options or {}

    def say(self, line):
        self.out(line)


def report(ctx, step, groups, extra=""):
    """Print a delta report: one line of counts by state (or kind), then the first ctx.show URLs of each."""
    keys = [k for k in STATES if k in groups] + sorted(k for k in groups if k not in STATES)
    counts = ", ".join(f"{k} {len(groups[k])}" for k in keys)
    ctx.say(f"{ctx.source.NAME} {step}{' (dry run)' if ctx.dry_run else ''}: {counts or 'nothing'}{extra}")
    for k in keys:
        for url in sorted(groups[k])[:ctx.show]:
            ctx.say(f"  {k}: {url}")
        if len(groups[k]) > ctx.show:
            ctx.say(f"  {k}: ... {len(groups[k]) - ctx.show} more")


# ---------------------------------------------------------------- the steps

def discover(ctx):
    """Step 1: the URLs the publisher lists now, with their dates, into <cache>/<source>/discovered.jsonl."""
    items = ctx.source.discover(ctx)
    seen = {}
    for item in items:
        seen.setdefault(item["url"], item)
    items = [seen[u] for u in sorted(seen)]
    write_jsonl(ctx.dir / "discovered.jsonl", items)
    complete = getattr(ctx, "complete", ctx.source.COMPLETE)
    (ctx.dir / "listing.json").write_text(json.dumps({"complete": complete}) + "\n", encoding="utf-8")
    by_kind = {}
    for item in items:
        by_kind.setdefault(item.get("kind") or "page", []).append(item["url"])
    report(ctx, "discover", by_kind)
    return items


def diff(ctx):
    """Step 2: each URL known to the root or listed now, by state, into <cache>/<source>/plan.jsonl.

    new: listed, not known; uncopied: known without a copy; recheck: copied, to be fetched to compare
    (the source's policy, or every copy with --recheck); changed / unchanged: copied, its converted
    page in the cache differs from / equals the copy (after the front matter); removed: copied, not
    listed, in the scope of a listing that is complete; unlisted: copied, not listed, where the listing
    is not complete or the URL is outside it; excluded: listed but known to be out of scope; failed:
    fetched or converted without a page."""
    listed = {i["url"]: i for i in read_jsonl(ctx.dir / "discovered.jsonl")}
    listing = ctx.dir / "listing.json"
    complete = json.loads(listing.read_text(encoding="utf-8"))["complete"] if listing.is_file() else ctx.source.COMPLETE
    known = ctx.source.known(ctx)
    excluded = ctx.source.excluded(ctx) if hasattr(ctx.source, "excluded") else set()
    converted = {c["url"]: c for c in read_jsonl(ctx.dir / "converted.jsonl")}
    fetched = {f["url"]: f for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    plan = []
    for url in sorted(set(listed) | set(known)):
        item, rec = listed.get(url), known.get(url)
        entry = {"url": url, "state": None, "path": rec.get("path") if rec else None,
                 "kind": (item or {}).get("kind") or (rec or {}).get("kind"), "date": (item or {}).get("date")}
        conv = converted.get(url)
        if url in excluded and not (rec and rec.get("path")):
            entry["state"] = "excluded"
        elif conv is not None and conv.get("state") == "excluded" and not (rec and rec.get("path")):
            entry["state"] = "excluded"
            entry["reason"] = conv.get("reason")
        elif conv is not None and conv.get("state") != "ok":
            entry["state"] = "failed"
            entry["reason"] = conv.get("reason")
        elif url in fetched and fetched[url].get("state") != "ok" and conv is None:
            entry["state"] = "failed"
            entry["reason"] = fetched[url].get("reason")
        elif rec is None:
            entry["state"] = "new"
        elif not rec.get("path"):
            entry["state"] = "uncopied"
        elif conv is not None:
            entry["state"] = ctx.source.compare(ctx, rec, conv)
        elif item is None:
            entry["state"] = "removed" if complete and ctx.source.in_scope(url) else "unlisted"
        elif ctx.recheck and ctx.source.wants_recheck(ctx, item, rec):
            entry["state"] = "recheck"
        else:
            continue  # copied, listed, not to be fetched this time
        if conv is not None and conv.get("state") == "ok":
            entry["copy"] = conv.get("rel")
        plan.append(entry)
    write_jsonl(ctx.dir / "plan.jsonl", plan)
    groups = {}
    for e in plan:
        groups.setdefault(e["state"], []).append(e["url"])
    report(ctx, "diff", groups)
    return plan


def fetch(ctx):
    """Step 3: the page of each URL whose state is new, recheck or uncopied (at most --limit), into the
    cache; one record a URL into <cache>/<source>/fetched.jsonl. With --dry-run it fetches nothing."""
    plan = read_jsonl(ctx.dir / "plan.jsonl")
    todo = sorted((e for e in plan if e["state"] in FETCHED), key=lambda e: (FETCHED.index(e["state"]), e["url"]))
    if ctx.limit is not None:
        todo = todo[:ctx.limit]
    if ctx.dry_run or not todo:
        report(ctx, "fetch", {"to fetch": [e["url"] for e in todo]} if todo else {})
        return []
    old = {f["url"]: f for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    for e in todo:
        old[e["url"]] = ctx.source.fetch_one(ctx, e)
    rows = [old[u] for u in sorted(old)]
    write_jsonl(ctx.dir / "fetched.jsonl", rows)
    groups = {}
    for e in todo:
        r = old[e["url"]]
        groups.setdefault("fetched" if r.get("state") == "ok" else "failed", []).append(e["url"])
    report(ctx, "fetch", groups, f" ({ctx.http.requests} requests)")
    return rows


def convert(ctx):
    """Step 4: each fetched page into the root's file format, under <cache>/<source>/out/<path in the
    repository>; one record a URL into <cache>/<source>/converted.jsonl. With --dry-run it writes
    nothing and reports what it would convert."""
    fetched = [f for f in read_jsonl(ctx.dir / "fetched.jsonl") if f.get("state") == "ok"]
    if ctx.dry_run or not fetched:
        report(ctx, "convert", {"to convert": [f["url"] for f in fetched]} if fetched else {})
        return []
    plan = {e["url"]: e for e in read_jsonl(ctx.dir / "plan.jsonl")}
    known = ctx.source.known(ctx)
    rows = {}
    for f in fetched:
        res = ctx.source.convert_one(ctx, f, known.get(f["url"]), plan.get(f["url"]))
        res["url"] = f["url"]
        if res.get("state") == "ok":
            for rel, data in res.pop("files").items():
                dest = ctx.dir / "out" / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                res.setdefault("written", []).append(rel)
        rows[f["url"]] = res
    write_jsonl(ctx.dir / "converted.jsonl", [rows[u] for u in sorted(rows)])
    groups = {}
    for u, r in rows.items():
        groups.setdefault("converted" if r.get("state") == "ok" else r.get("state") or "failed", []).append(u)
    report(ctx, "convert", groups)
    return list(rows.values())


def compare_bodies(ctx, rec, conv):
    """changed or unchanged: the converted copy's bytes after its front matter against the copy's."""
    old = (ctx.repo / rec["path"]).read_bytes() if (ctx.repo / rec["path"]).is_file() else b""
    new = (ctx.dir / "out" / conv["rel"]).read_bytes()
    return "unchanged" if body_of(old) == body_of(new) else "changed"


def seal_index(repo, root, written):
    """Give the manifest records of the index files written (<root>/index/*, not the manifest) the
    sha256 of their new bytes."""
    manifest = pathlib.Path(repo) / root / "index" / "manifest.jsonl"
    index = {rel for rel in written if rel.startswith(f"{root}/index/") and rel != f"{root}/index/manifest.jsonl"}
    if not manifest.is_file() or not index:
        return
    rows = read_jsonl(manifest)
    for r in rows:
        if r["path"] in index and r.get("sha256") and (pathlib.Path(repo) / r["path"]).is_file():
            r["sha256"] = sha256((pathlib.Path(repo) / r["path"]).read_bytes())
    write_jsonl(manifest, rows)


def update_sums(repo, written):
    """Rewrite the lines of SHA256SUMS of the files written (a removed file's line dropped), sorted by path."""
    sums = pathlib.Path(repo) / "SHA256SUMS"
    if not sums.is_file() or not written:
        return
    lines = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        lines[name] = digest
    for rel in written:
        f = pathlib.Path(repo) / rel
        if f.is_file():
            lines[rel] = sha256(f.read_bytes())
        else:
            lines.pop(rel, None)
    sums.write_text("".join(f"{lines[n]}  {n}\n" for n in sorted(lines, key=lambda n: n.encode())), encoding="utf-8")


def apply(ctx):
    """Step 5: the new and changed copies of the plan into the repository, by the source's apply_plan
    (a new copy with its records; a changed copy through tools/refresh.py, which keeps the copy it
    replaces). Removed URLs are reported, never deleted. With --dry-run it writes nothing."""
    plan = read_jsonl(ctx.dir / "plan.jsonl")
    todo = [e for e in plan if e["state"] in ("new", "uncopied", "changed") and e.get("copy")]
    groups = {}
    for e in todo:
        groups.setdefault("add" if e["state"] in ("new", "uncopied") else "replace", []).append(e["url"])
    for e in plan:
        if e["state"] == "removed":
            groups.setdefault("removed (kept, a reviewer decides)", []).append(e["url"])
    if ctx.dry_run or not todo:
        report(ctx, "apply", groups)
        return []
    written = ctx.source.apply_plan(ctx, todo)
    seal_index(ctx.repo, ctx.source.ROOT, written)
    update_sums(ctx.repo, sorted(set(written)))
    report(ctx, "apply", groups, f" ({len(set(written))} files written)")
    return sorted(set(written))


STEPS = {"discover": discover, "diff": diff, "fetch": fetch, "convert": convert, "apply": apply}


# ---------------------------------------------------------------- applying to a root

def add_copies(ctx, root, adds, sources=None):
    """Write new copies and their manifest records in the root (and, with sources, the record of each
    URL in <root>/index/sources.jsonl), and a fetch log <root>/raw/fetch-logs/refresh-<date>-<source>.jsonl.
    adds: dicts {rel, data, class, source, title, extra: {rel: bytes, ...} (raw files of the copy),
    source_record (a sources.jsonl record or None)}. The written paths."""
    manifest_rel = f"{root}/index/manifest.jsonl"
    rows = read_jsonl(ctx.repo / manifest_rel)
    paths = {r["path"] for r in rows}
    written = []
    for a in adds:
        if a["rel"] in paths or (ctx.repo / a["rel"]).exists():
            ctx.say(f"  exists, not added: {a['rel']}")
            continue
        for rel, data in [(a["rel"], a["data"])] + sorted((a.get("extra") or {}).items()):
            f = ctx.repo / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
            written.append(rel)
            rows = [r for r in rows if r["path"] != rel]
            rows.append({"path": rel, "sha256": sha256(data), "class": a["class"] if rel == a["rel"] else "raw",
                         "source": a["source"], "copied": ctx.date, "title": a["title"], "former": []})
            paths.add(rel)
    if sources is not None:
        src_rel = f"{root}/index/{sources}"
        recs = {r["url"]: r for r in read_jsonl(ctx.repo / src_rel)}
        for a in adds:
            if a.get("source_record") and a["rel"] in written:
                recs[a["source"]] = a["source_record"]
        write_jsonl(ctx.repo / src_rel, [recs[u] for u in sorted(recs, key=lambda u: u.encode())])
        written.append(src_rel)
    rows.sort(key=lambda r: r["path"].encode())
    write_jsonl(ctx.repo / manifest_rel, rows)
    written.append(manifest_rel)
    return written


def fetch_log(ctx, root, urls):
    """Write <root>/raw/fetch-logs/refresh-<date>-<source>.jsonl, one record a URL of urls: its fetch
    record (no local file name) with the outcome of its conversion as state (ok, excluded, failed),
    its reason and its copy; with its manifest record. The written paths."""
    fetched = {f["url"]: f for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    converted = {c["url"]: c for c in read_jsonl(ctx.dir / "converted.jsonl")}
    recs = []
    for u in sorted(set(urls)):
        if u not in fetched:
            continue
        r = {k: v for k, v in fetched[u].items() if k != "file"}
        c = converted.get(u)
        if c is not None:
            r["state"] = c.get("state")
            if c.get("reason"):
                r["reason"] = c["reason"]
            if c.get("rel"):
                r["copy"] = c["rel"]
        recs.append(r)
    rel = f"{root}/raw/fetch-logs/refresh-{ctx.date}-{ctx.source.NAME}.jsonl"
    old = read_jsonl(ctx.repo / rel)
    merged = {r["url"]: r for r in old + recs}
    write_jsonl(ctx.repo / rel, [merged[u] for u in sorted(merged)])
    manifest_rel = f"{root}/index/manifest.jsonl"
    rows = [r for r in read_jsonl(ctx.repo / manifest_rel) if r["path"] != rel]
    rows.append({"path": rel, "sha256": sha256((ctx.repo / rel).read_bytes()), "class": "raw", "source": None,
                 "copied": ctx.date, "title": None, "former": []})
    rows.sort(key=lambda r: r["path"].encode())
    write_jsonl(ctx.repo / manifest_rel, rows)
    return [rel, manifest_rel]


def replace_copies(ctx, root, changes):
    """Replace changed copies through tools/refresh.py (the replaced copy kept under raw/superseded/,
    changes.jsonl appended); changes: (rel, new bytes). The written paths."""
    refresh = load("refresh_tool", REPO / "tools" / "refresh.py")
    written = []
    for rel, data in changes:
        old_sha = sha256((ctx.repo / rel).read_bytes())
        line = refresh.refresh(ctx.repo, rel, data, ctx.date, root=root)
        ctx.say(f"  {line}")
        cp = refresh.checker(ctx.repo, root)
        written += [rel, cp.superseded_path(rel, old_sha), cp.CHANGES, cp.MANIFEST]
    return written
