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
import stat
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
STATES = ("new", "alias", "changed", "unchanged", "recheck", "uncopied", "removed", "unlisted", "excluded",
          "failed")
FETCHED = ("new", "uncopied", "recheck")  # the states whose page the fetch step fetches, in this order
COPY_CLASSES = ("documentation", "writing", "talk")  # the classes of a copy (specs/palantir.md R58, R59)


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
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        raise ValueError(f"{path}: invalid UTF-8: {e}") from e
    rows = []
    for lineno, line in enumerate(text.split("\n"), 1):
        line = line.rstrip("\r")
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except ValueError as e:
            raise ValueError(f"{path}:{lineno}: invalid JSON: {e}") from e
        if not isinstance(obj, dict):
            raise ValueError(f"{path}:{lineno}: expected JSON object")
        rows.append(obj)
    return rows


def atomic_write_bytes(path, data):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        try:
            st = os.lstat(path)
            mode = stat.S_IMODE(st.st_mode) if stat.S_ISREG(st.st_mode) else 0o644
        except FileNotFoundError:
            mode = 0o644
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def atomic_write_text(path, text):
    atomic_write_bytes(path, text.encode("utf-8"))


def dump_jsonl(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def write_jsonl(path, rows):
    atomic_write_text(path, dump_jsonl(rows))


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


def is_transient_status(status):
    """True for a network failure (None), rate limit (429), or server error (5xx)."""
    return status is None or (isinstance(status, int) and not isinstance(status, bool) and (status == 429 or 500 <= status < 600))


def is_transient_fetch(rec):
    """True when a fetched.jsonl failure record came from a transient/retryable error."""
    if not isinstance(rec, dict) or rec.get("state") == "ok":
        return False
    reason = str(rec.get("reason") or "")
    if reason == "robots.txt disallows":
        return False
    if "status" in rec:
        return is_transient_status(rec.get("status"))
    return bool(re.match(r"^(?:no answer|not fetched|robots\.txt unavailable|(?:wayback )?http (?:None|429|5\d\d))\b", reason))


def item_key(rec):
    """The item of a copy's manifest record (specs/palantir.md R58, R59): its item, else its source, else
    path: and its first former path (or its path)."""
    return rec.get("item") or rec.get("source") or "path:" + ((rec.get("former") or []) + [rec.get("path")])[0]


def copy_urls(repo, root):
    """({url: path} of the item, source and aliases of each copy of the root, {alias: path} of its
    aliases alone), from <root>/index/manifest.jsonl; both empty without one."""
    every, aliases = {}, {}
    for r in read_jsonl(pathlib.Path(repo) / root / "index" / "manifest.jsonl") if root else []:
        if r.get("class") not in COPY_CLASSES or not isinstance(r.get("path"), str):
            continue
        for u in r.get("aliases") or []:
            aliases.setdefault(u, r["path"])
        for u in [item_key(r), r.get("source")] + list(r.get("aliases") or []):
            if isinstance(u, str) and u:
                every.setdefault(u, r["path"])
    return every, aliases


class Http:
    """GET into a file of the cache, politely: robots.txt of the host first (a 4xx robots.txt except
    429 allows all; 429, 5xx or an unreachable one blocks the host), PAUSE seconds between two
    requests to one host, the generic USER_AGENT, no cookie. A file already in the cache is not
    fetched again. get may be given (tests): a function url -> (status, final url, content type,
    body bytes)."""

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

    def _robots_check(self, url):
        u = urllib.parse.urlsplit(url)
        host = u.netloc
        if host not in self.robots:
            meta = self.fetch(f"{u.scheme}://{host}/robots.txt", self.cache / "robots" / f"{host}.txt", robots=True)
            parser = urllib.robotparser.RobotFileParser()
            transient = meta is None or is_transient_status(meta.get("status"))
            if transient:
                why = "no answer" if (meta is None or meta.get("status") is None) else f"http {meta.get('status')}"
                return False, f"robots.txt unavailable ({why})"
            if meta["status"] >= 400:
                parser.allow_all = True
            else:
                parser.parse((self.cache / "robots" / f"{host}.txt").read_text("utf-8", "replace").splitlines())
            self.robots[host] = parser
        if self.robots[host].can_fetch(USER_AGENT, url):
            return True, None
        return False, "robots.txt disallows"

    def allowed(self, url):
        ok, _ = self._robots_check(url)
        return ok

    def fetch(self, url, dest, robots=False):
        """The meta record {url, status, final, content_type, bytes, sha256, fetched_at} of dest, fetched
        now unless it is in the cache (transient failures — None, 429, 5xx — are never cached and are
        retried on rerun); None when offline and not cached; status null and a reason when robots.txt
        refuses it or no answer came."""
        dest = pathlib.Path(dest)
        meta_path = dest.with_name(dest.name + ".meta.json")
        if meta_path.is_file():
            try:
                cached = json.loads(meta_path.read_text(encoding="utf-8"))
                if not isinstance(cached, dict) or "status" not in cached:
                    raise ValueError("meta record missing status")
                st = cached["status"]
                if st is not None and (not isinstance(st, int) or isinstance(st, bool) or not (100 <= st <= 599)):
                    raise ValueError("meta status is invalid")
                if st is not None and st < 400:
                    if not dest.is_file():
                        raise ValueError("meta body file missing")
                    if isinstance(cached.get("bytes"), int) and dest.stat().st_size != cached["bytes"]:
                        raise ValueError("meta body size mismatch")
            except (OSError, ValueError):
                if self.offline:
                    return None
                try:
                    meta_path.unlink(missing_ok=True)
                except OSError:
                    pass
                cached = None
            if cached is not None:
                if not is_transient_status(cached.get("status")):
                    return cached
                if self.offline:
                    return cached
        if self.offline:
            return None
        if not robots:
            ok, reason = self._robots_check(url)
            if not ok:
                return {"url": url, "status": None, "reason": reason}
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
        if is_transient_status(status):  # transient failure: never cached, retried on rerun
            meta["reason"] = "no answer" if status is None else f"http {status}"
            return meta
        atomic_write_bytes(dest, body)
        atomic_write_text(meta_path, json.dumps(meta, ensure_ascii=False) + "\n")
        return meta

    def invalidate(self, dest):
        if self.offline:
            return
        dest = pathlib.Path(dest)
        dest.with_name(dest.name + ".meta.json").unlink(missing_ok=True)
        dest.unlink(missing_ok=True)


def curl_get(url):
    """(status, final url, content type, body) of a GET by curl, redirects followed, compressed.
    Returns status None on non-zero curl exit or timeout so truncated downloads never look complete."""
    fd, tmp = tempfile.mkstemp(prefix="corpus-refresh-")
    os.close(fd)
    try:
        try:
            done = subprocess.run(
                ["curl", "-sS", "-L", "--compressed", "--connect-timeout", "15", "--max-time", str(TIMEOUT),
                 "-A", USER_AGENT, "-H", "Accept-Language: en", "-o", tmp,
                 "-w", "%{http_code}\t%{url_effective}\t%{content_type}", url],
                capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=TIMEOUT + 30)
        except subprocess.TimeoutExpired:
            return None, url, "", b""
        if done.returncode != 0:
            return None, url, "", b""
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
                 recheck=None, recheck_all=False, urls=None, show=SHOW, out=None, options=None):
        self.source = source
        self.repo = pathlib.Path(repo)
        self.dir = pathlib.Path(cache) / source.NAME
        self.http = http or Http(pathlib.Path(cache) / "http")
        self.date = date or today()
        self.dry_run = dry_run
        self.limit = limit
        self.recheck = source.RECHECK if recheck is None else recheck
        self.recheck_all = bool(recheck_all)
        self.urls = set(urls) if urls else None
        self.not_compared = 0
        self.failed = False
        self.show = show
        self.lines = []
        self.out = out or (lambda line: (self.lines.append(line), print(line, flush=True)))
        self.options = options or {}
        self.convert_errors = []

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
    complete = False if getattr(ctx, "urls", None) else getattr(ctx, "complete", ctx.source.COMPLETE)
    incomplete = sorted(getattr(ctx, "incomplete_sections", ()))
    (ctx.dir / "listing.json").write_text(
        json.dumps({"complete": complete, "incomplete_sections": incomplete}) + "\n", encoding="utf-8")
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
    if listing.is_file():
        try:
            meta = json.loads(listing.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
            raise SystemExit(f"{ctx.source.NAME} diff: listing.json unreadable: {e}") from e
        if not isinstance(meta, dict) or "complete" not in meta or not isinstance(meta["complete"], bool):
            raise SystemExit(f"{ctx.source.NAME} diff: listing.json must be a JSON object with boolean complete")
        complete = meta["complete"]
        raw_inc = meta.get("incomplete_sections", [])
        if not isinstance(raw_inc, list) or not all(isinstance(s, str) for s in raw_inc):
            raise SystemExit(f"{ctx.source.NAME} diff: listing.json incomplete_sections must be a list of strings")
        incomplete_sections = set(raw_inc)
    else:
        complete, incomplete_sections = ctx.source.COMPLETE, set()
    known = ctx.source.known(ctx)
    excluded = ctx.source.excluded(ctx) if hasattr(ctx.source, "excluded") else set()
    converted = {c["url"]: c for c in read_jsonl(ctx.dir / "converted.jsonl")}
    fetched = {f["url"]: f for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    every, recorded = copy_urls(ctx.repo, getattr(ctx.source, "ROOT", None))
    aliased = alias_targets(ctx, listed, known, converted, every, recorded)
    listed_paths = {recorded[u] for u in listed if u in recorded} | set(aliased.values())
    urls_to_check = sorted(listed) if ctx.urls else sorted(set(listed) | set(known))
    plan = []
    not_compared = 0
    for url in urls_to_check:
        item, rec = listed.get(url), known.get(url)
        entry = {"url": url, "state": None, "path": rec.get("path") if rec else None,
                 "kind": (item or {}).get("kind") or (rec or {}).get("kind"), "date": (item or {}).get("date")}
        frec, conv = fetched.get(url), converted.get(url)
        if url in excluded and not (rec and rec.get("path")):
            entry["state"] = "excluded"
        elif conv is not None and conv.get("state") == "excluded" and not (rec and rec.get("path")):
            entry["state"] = "excluded"
            entry["reason"] = conv.get("reason")
        elif url in aliased:
            entry["state"] = "alias"
            entry["alias_of"] = aliased[url]
            if conv is not None and conv.get("reason"):
                entry["reason"] = conv["reason"]
        elif url in recorded and not (rec and rec.get("path")):
            continue  # listed, already an alias of a copy: that copy is listed
        elif conv is not None and conv.get("state") != "ok":
            entry["state"] = "failed"
            entry["reason"] = conv.get("reason")
            if conv.get("retryable"):
                entry["retryable"] = True
        elif frec is not None and frec.get("state") != "ok" and conv is None:
            entry["state"] = "failed"
            entry["reason"] = frec.get("reason")
            if frec.get("retryable") or is_transient_fetch(frec):
                entry["retryable"] = True
        elif rec is None:
            entry["state"] = "new"
        elif not rec.get("path"):
            entry["state"] = "uncopied"
        elif conv is not None:
            entry["state"] = ctx.source.compare(ctx, rec, conv)
        elif item is None and rec["path"] in listed_paths:
            continue  # not listed, but the copy is, at an alias of it (a retitled post, a redirect)
        elif item is None:
            sec = ctx.source.section_of(url) if hasattr(ctx.source, "section_of") else None
            entry["state"] = "removed" if complete and ctx.source.in_scope(url) and sec not in incomplete_sections else "unlisted"
        elif ctx.urls or (ctx.recheck_all and not getattr(ctx.source, "OWN_STEPS", ())) or (ctx.recheck and ctx.source.wants_recheck(ctx, item, rec)):
            entry["state"] = "recheck"
        else:
            not_compared += 1
            continue  # copied, listed, not to be fetched this time
        if conv is not None and conv.get("state") == "ok":
            entry["copy"] = conv.get("rel")
        plan.append(entry)
    ctx.not_compared = not_compared
    (ctx.dir / "stats.json").write_text(json.dumps({"not_compared": not_compared}) + "\n", encoding="utf-8")
    write_jsonl(ctx.dir / "plan.jsonl", plan)
    groups = {}
    for e in plan:
        groups.setdefault(e["state"], []).append(e["url"])
    report(ctx, "diff", groups)
    return plan


def alias_targets(ctx, listed, known, converted, every, recorded):
    """{url: path} of the URLs listed and not copied that are another URL of a copy of the root, not yet
    one of its aliases: a page whose fetch ended at a copied URL (its conversion's state alias), or what
    the source's alias_of finds (palantir-blog: a post with the Medium id of a copied post)."""
    hook = getattr(ctx.source, "alias_of", None)
    out = {}
    for url in sorted(listed):
        rec = known.get(url)
        if (rec and rec.get("path")) or url in recorded:
            continue
        conv = converted.get(url)
        if conv is not None and conv.get("state") == "alias" and conv.get("alias_of"):
            out[url] = conv["alias_of"]
        elif hook is not None:
            path = hook(ctx, url, every)
            if path:
                out[url] = path
    return out


def fetch(ctx):
    """Step 3: the page of each URL whose state is new, recheck or uncopied (or a retryable failed
    row when online; at most --limit), into the cache; one record a URL into
    <cache>/<source>/fetched.jsonl. With --dry-run it fetches nothing."""
    plan = read_jsonl(ctx.dir / "plan.jsonl")
    def want(e):
        return e["state"] in FETCHED or (not ctx.http.offline and e["state"] == "failed" and bool(e.get("retryable")))
    def rank(e):
        return FETCHED.index(e["state"]) if e["state"] in FETCHED else len(FETCHED)
    todo = sorted((e for e in plan if want(e)), key=lambda e: (rank(e), e["url"]))
    if ctx.limit is not None:
        todo = todo[:ctx.limit]
    if ctx.dry_run or not todo:
        report(ctx, "fetch", {"to fetch": [e["url"] for e in todo]} if todo else {})
        return []
    old = {f["url"]: f for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    conv = {c["url"]: c for c in read_jsonl(ctx.dir / "converted.jsonl")}
    for e in todo:
        u = e["url"]
        rec_f = old.get(u, {})
        f_path = rec_f.get("file")
        if (
            not ctx.http.offline
            and f_path
            and rec_f.get("route") != "rss"
            and (rec_f.get("retryable") or is_transient_fetch(rec_f) or conv.get(u, {}).get("retryable"))
        ):
            discover_dir = (ctx.dir / "discover").resolve()
            if discover_dir not in pathlib.Path(f_path).resolve().parents:
                ctx.http.invalidate(f_path)
        old[u] = ctx.source.fetch_one(ctx, e)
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
    every, _ = copy_urls(ctx.repo, getattr(ctx.source, "ROOT", None))
    rows = {}
    errors = []
    refused = []
    for f in fetched:
        rec, final = known.get(f["url"]), f.get("final")
        if final and final != f["url"] and final in every and not (rec and rec.get("path")):
            # the page ends at a copied URL (a redirect): an alias of that copy, no copy of its own
            res = {"state": "alias", "alias_of": every[final], "reason": f"redirects to {final}, a copied page"}
        else:
            try:
                res = ctx.source.convert_one(ctx, f, rec, plan.get(f["url"]))
            except Exception as e:
                reason = f"convert error ({type(e).__name__}: {str(e)[:120]})"
                res = {"state": "failed", "reason": reason, "retryable": True}
                errors.append((f["url"], reason))
        fail_run = bool(res.pop("fail_run", False))
        res["url"] = f["url"]
        if res.get("state") == "failed" and fail_run:
            refused.append((f["url"], res.get("reason") or "failed"))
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
    if errors:
        if not hasattr(ctx, "convert_errors"):
            ctx.convert_errors = []
        ctx.convert_errors.extend(errors)
        for u, reason in errors:
            ctx.say(f"  convert error: {u}: {reason}")
    if refused:
        ctx.failed = True
        for u, reason in refused:
            ctx.say(f"  refused: {u}: {reason}")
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
    replaces), then what the run observed of the copies on their manifest records (registry): each URL
    of state alias appended to its copy's aliases, and a copy's publisher_state. Removed URLs are
    reported, never deleted. With --dry-run it writes nothing. The members are reported on a line of
    their own, `<source> apply records: alias <n>, state <n>`, with their URLs."""
    plan = read_jsonl(ctx.dir / "plan.jsonl")
    todo = [e for e in plan if e["state"] in ("new", "uncopied", "changed") and e.get("copy")]
    groups = {}
    for e in todo:
        groups.setdefault("add" if e["state"] in ("new", "uncopied") else "replace", []).append(e["url"])
    for e in plan:
        if e["state"] == "removed":
            groups.setdefault("removed (kept, a reviewer decides)", []).append(e["url"])
    reg = registry(ctx, plan)
    members = {}
    for url, _ in reg["alias"]:
        members.setdefault("alias", []).append(url)
    for url, _, state in reg["state"]:
        members.setdefault("state", []).append(f"{url} {state}")
    if ctx.dry_run or not (todo or members):
        report(ctx, "apply", groups)
        if members:
            report(ctx, "apply records", members)
        return []
    written = ctx.source.apply_plan(ctx, todo) if todo else []
    failed = getattr(ctx, "_apply_failed", [])
    if failed:
        failed_urls = {u for u, _ in failed}
        for k in ("add", "replace"):
            if k in groups:
                kept = [u for u in groups[k] if u not in failed_urls]
                if kept:
                    groups[k] = kept
                else:
                    del groups[k]
    if members:
        written += write_registry(ctx, ctx.source.ROOT, reg)
    seal_index(ctx.repo, ctx.source.ROOT, written)
    update_sums(ctx.repo, sorted(set(written)))
    report(ctx, "apply", groups, f" ({len(set(written))} files written)")
    if members:
        report(ctx, "apply records", members)
    if failed:
        ctx.failed = True
    return sorted(set(written))


def registry(ctx, plan):
    """What the plan observed of the copies of the root, to be written on their manifest records
    (specs/refresh.md R20, R22): {"alias": [(url, path)], "state": [(url, path, publisher_state)]}.
    alias: each URL of state alias, for the copy it ends at. state: removed or unlisted for a copied URL
    of that state whose record does not hold it already; listed for a copy whose record holds another
    publisher_state while its URL, or an alias of it, is listed. A copy without the member that is
    listed is left as it is; nothing else is written (no duplicate_of)."""
    root = getattr(ctx.source, "ROOT", None)
    rows = {r["path"]: r for r in read_jsonl(ctx.repo / f"{root}/index/manifest.jsonl")
            if r.get("class") in COPY_CLASSES} if root else {}
    out = {"alias": [], "state": []}
    if not rows:
        return out
    out["alias"] = [(e["url"], e["alias_of"]) for e in plan if e["state"] == "alias" and e.get("alias_of") in rows]
    if ctx.urls:
        return out  # single-URL intake never writes publisher_state for unrelated copies
    _, recorded = copy_urls(ctx.repo, root)
    listed = {i["url"] for i in read_jsonl(ctx.dir / "discovered.jsonl")}
    listed_paths = {recorded[u] for u in listed if u in recorded} | {p for _, p in out["alias"]}
    seen = set()
    for e in plan:
        path = e.get("path")
        if e["state"] in ("removed", "unlisted") and path in rows and path not in seen:
            seen.add(path)
            if e["state"] == "unlisted" and rows[path].get("publisher_state") == "removed":
                continue
            if rows[path].get("publisher_state") != e["state"]:
                out["state"].append((e["url"], path, e["state"]))
    for url, rec in sorted(ctx.source.known(ctx).items()):
        path = rec.get("path")
        if path in rows and path not in seen and (url in listed or path in listed_paths) \
                and rows[path].get("publisher_state") not in (None, "listed"):
            seen.add(path)
            out["state"].append((url, path, "listed"))
    return out


def write_registry(ctx, root, reg):
    """Write reg (registry) on the manifest records of the root: a URL appended to its copy's aliases
    once (never one that is already the item or an alias of a copy of the root, R60), a copy's
    publisher_state set; and the fetch log of the alias URLs fetched. The written paths."""
    manifest_rel = f"{root}/index/manifest.jsonl"
    rows = read_jsonl(ctx.repo / manifest_rel)
    by_path = {r["path"]: r for r in rows if r.get("class") in COPY_CLASSES}
    taken = set()
    for r in by_path.values():
        taken |= {item_key(r)} | set(r.get("aliases") or [])
    for url, path in reg["alias"]:
        if url in taken or path not in by_path:
            ctx.say(f"  alias not added (already an item or alias of the root): {url}")
            continue
        by_path[path]["aliases"] = list(by_path[path].get("aliases") or []) + [url]
        taken.add(url)
    for _, path, state in reg["state"]:
        if path in by_path:
            if state == "unlisted" and by_path[path].get("publisher_state") == "removed":
                continue
            by_path[path]["publisher_state"] = state
    write_jsonl(ctx.repo / manifest_rel, rows)
    written = [manifest_rel]
    fetched = {f["url"] for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    if any(url in fetched for url, _ in reg["alias"]):
        written += fetch_log(ctx, root, [url for url, _ in reg["alias"]])
    return written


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
            if c.get("retryable"):
                r["retryable"] = True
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
    changes.jsonl appended, with the kind of the change when the sha256 of the source each copy was
    converted from is known: specs/refresh.md R23); changes: (rel, new bytes). The written paths."""
    refresh = load("refresh_tool", REPO / "tools" / "refresh.py")
    fetched = {f["url"]: f for f in read_jsonl(ctx.dir / "fetched.jsonl")}
    source_sha = {}
    for c in read_jsonl(ctx.dir / "converted.jsonl"):
        f = fetched.get(c["url"]) or {}
        if c.get("state") == "ok" and c.get("rel") and isinstance(f.get("sha256"), str):
            source_sha[c["rel"]] = f["sha256"]
    written = []
    for rel, data in changes:
        old_sha = sha256((ctx.repo / rel).read_bytes())
        line = refresh.refresh(ctx.repo, rel, data, ctx.date, root=root, source_sha256=source_sha.get(rel))
        ctx.say(f"  {line}")
        cp = refresh.checker(ctx.repo, root)
        written += [rel, cp.superseded_path(rel, old_sha), cp.CHANGES, cp.MANIFEST]
    return written
