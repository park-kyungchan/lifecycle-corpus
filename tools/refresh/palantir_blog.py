"""Source palantir-blog: the posts of the Medium publication at blog.palantir.com, root palantir/,
records palantir/index/sources.jsonl of kind blog (specs/palantir.md R4, R20b).

discover  the publication's sitemap https://blog.palantir.com/sitemap/sitemap.xml (its post URLs, one
          path segment ending in Medium's hexadecimal id, with lastmod) and its feed
          https://blog.palantir.com/feed (the ten newest posts, with their dates). When the sitemap does
          not answer, its newest Wayback Machine snapshot is read instead, and the listing is then not
          complete (a copied post it lacks is unlisted, not removed).
fetch     a post's page is behind Cloudflare's bot check: it is read from the Wayback Machine,
          https://web.archive.org/web/<year>id_/<url> (the snapshot nearest the run's year, the page as
          archived without the archive's toolbar; curl --compressed). A post that has no snapshot yet and
          is in the feed is read from the feed (route rss).
convert   tools/pages.py blog (--via the snapshot URL, or --rss).
diff      the body after the front matter. Posts are not fetched again to compare unless --recheck. A
          post not copied whose Medium post id (the trailing 12 hexadecimal digits of its URL) is that of
          a copied post is the same post retitled: state alias, not fetched (alias_of).
apply     a new post: palantir/writing/blog/<slug as a file name>.md, its manifest record and its
          sources.jsonl record (kind blog); a changed post through tools/refresh.py.
"""
import argparse
import contextlib
import io
import re
import unicodedata
import urllib.parse
import xml.etree.ElementTree

import importlib.util
import pathlib
import sys

if "corpus_refresh_common" not in sys.modules:  # loaded alone, as in the tests
    _spec = importlib.util.spec_from_file_location("corpus_refresh_common", pathlib.Path(__file__).with_name("common.py"))
    sys.modules["corpus_refresh_common"] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(sys.modules["corpus_refresh_common"])
common = sys.modules["corpus_refresh_common"]

NAME = "palantir-blog"
ROOT = "palantir"
COMPLETE = True  # the live sitemap lists every post; set False when only a snapshot of it was read
RECHECK = False
BLOG = "https://blog.palantir.com"
SITEMAP = BLOG + "/sitemap/sitemap.xml"
FEED = BLOG + "/feed"
WAYBACK = "https://web.archive.org/web/{stamp}id_/{url}"
POST = re.compile(r"https://blog\.palantir\.com/[^/?#]+-[0-9a-f]{8,12}")
TR = {ord("ł"): "l", ord("Ł"): "L", ord("ø"): "o", ord("Ø"): "O", ord("æ"): "ae", ord("ß"): "ss", ord("đ"): "d"}


def pages():
    return common.load("pages_tool", common.REPO / "tools" / "pages.py")


def file_name(url):
    """The copy's file name of a post URL: its last segment, unquoted, accents and case folded, every run
    of other characters one hyphen (the names of the collection of 2026-12-05)."""
    slug = urllib.parse.unquote(url.rstrip("/").rsplit("/", 1)[1])
    s = unicodedata.normalize("NFKD", slug.translate(TR))
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def feed_items(data):
    """(post URL without query, title, YYYY-MM-DD) of each item of the feed."""
    channel = xml.etree.ElementTree.fromstring(data)
    out = []
    for item in channel.iter("item"):
        link = (item.findtext("link") or "").split("?")[0]
        out.append((link, (item.findtext("title") or "").strip(), pages()._iso_date(item.findtext("pubDate") or "")))
    return out


def discover(ctx):
    known_by_key = {urllib.parse.unquote(u): u for u in known(ctx)}

    def as_known(u):
        return known_by_key.get(urllib.parse.unquote(u), u)

    if ctx.urls:
        out = []
        for u in sorted(ctx.urls):
            u = u.split("?")[0]
            if not POST.fullmatch(u):
                raise SystemExit(f"palantir-blog --url: out of scope: {u}")
            out.append({"url": as_known(u), "kind": "blog", "date": None, "title": None})
        return out

    items = {}
    meta = ctx.http.fetch(SITEMAP, ctx.dir / "discover" / "sitemap.xml")
    sm_file = ctx.dir / "discover" / "sitemap.xml"
    if not meta or meta.get("status") != 200 or b"<urlset" not in sm_file.read_bytes()[:2000]:
        ctx.http.invalidate(sm_file)
        ctx.say(f"  discover: {SITEMAP} gave {meta and meta.get('status')}; reading its newest Wayback snapshot")
        meta = ctx.http.fetch(WAYBACK.format(stamp=ctx.date[:4] + "1231", url=SITEMAP),
                              ctx.dir / "discover" / "sitemap-wayback.xml")
        sm_file = ctx.dir / "discover" / "sitemap-wayback.xml"
        ctx.complete = False
    if meta and meta.get("status") == 200:
        try:
            sm_entries = common.sitemap_urls(sm_file.read_bytes())
        except ValueError as e:
            ctx.http.invalidate(sm_file)
            raise SystemExit(f"palantir-blog discover: {sm_file.name} {e}; the listing would be incomplete") from e
        for loc, lastmod in sm_entries:
            loc = loc.split("?")[0]
            if POST.fullmatch(loc):
                items[as_known(loc)] = {"url": as_known(loc), "kind": "blog", "date": lastmod, "title": None}
    else:
        ctx.http.invalidate(sm_file)
        raise SystemExit(f"palantir-blog discover: sitemap unreadable ({meta and meta.get('status')}); the listing would be incomplete")
    feed_file = ctx.dir / "discover" / "feed.xml"
    fmeta = ctx.http.fetch(FEED, feed_file)
    if not fmeta or fmeta.get("status") != 200:
        ctx.http.invalidate(feed_file)
        raise SystemExit(f"palantir-blog discover: feed unreadable ({fmeta and fmeta.get('status')}); the listing would be incomplete")
    try:
        fitems = feed_items(feed_file.read_bytes())
    except xml.etree.ElementTree.ParseError as e:
        ctx.http.invalidate(feed_file)
        raise SystemExit(f"palantir-blog discover: feed unreadable ({e}); the listing would be incomplete") from e
    for link, title, date in fitems:
        if POST.fullmatch(link):
            u = as_known(link)
            items[u] = {"url": u, "kind": "blog", "date": date or (items.get(u) or {}).get("date"),
                        "title": title or None, "in_feed": True}
    return list(items.values())


def known(ctx):
    return {r["url"]: {"path": r.get("path"), "kind": "blog", "title": r.get("title"), "date": r.get("date_published")}
            for r in common.read_jsonl(ctx.repo / "palantir/index/sources.jsonl") if r.get("kind") == "blog"}


def in_scope(url):
    return bool(POST.fullmatch(url))


MEDIUM_ID = re.compile(r"https://blog\.palantir\.com/[^/?#]+-([0-9a-f]{12})/?")


def medium_id(url):
    """The Medium post id of a post URL (its trailing 12 hexadecimal digits), else None."""
    m = MEDIUM_ID.fullmatch(url.split("?")[0]) if isinstance(url, str) else None
    return m.group(1) if m else None


def alias_of(ctx, url, copied):
    """The path of the copy of a post whose Medium post id is url's (a retitled post: Medium keeps the id
    and changes the slug), from copied ({url: path} of the copies of the root); None when none is."""
    pid = medium_id(url)
    if pid is None:
        return None
    cached = getattr(ctx, "_medium_ids", None)
    if cached is None or cached[0] is not copied:
        ids = {}
        for u, path in sorted(copied.items()):
            if medium_id(u):
                ids.setdefault(medium_id(u), path)
        cached = ctx._medium_ids = (copied, ids)
    return cached[1].get(pid)


def wants_recheck(ctx, item, rec):
    return True  # only with --recheck (RECHECK is False)


def raw_file(ctx, url, route):
    return ctx.dir / "raw" / route / (file_name(url) + (".xml" if route == "rss" else ".html"))


def fetch_one(ctx, entry):
    url = entry["url"]
    via = WAYBACK.format(stamp=ctx.date[:4], url=url)
    meta = ctx.http.fetch(via, raw_file(ctx, url, "wayback"))
    status = meta.get("status") if meta else None
    rec = {"url": url, "state": "failed", "route": "wayback", "raw_url": via, "status": status}
    if status == 200:
        text = raw_file(ctx, url, "wayback").read_text("utf-8", "replace")
        if not re.search(r"</(?:body|html)\s*>", text, re.I):
            rec.update(reason="truncated HTML (missing </body> and </html>)", retryable=True, file=str(raw_file(ctx, url, "wayback")))
        elif pages().read_blog_html(text) is not None:
            rec.update(state="ok", raw_url=meta.get("final") or via, bytes=meta.get("bytes"),
                       sha256=meta.get("sha256"), fetched_at=meta.get("fetched_at"), file=str(raw_file(ctx, url, "wayback")))
            return rec
        else:
            rec.update(reason="the snapshot holds no post", retryable=True, file=str(raw_file(ctx, url, "wayback")))
    elif meta is None:
        rec.update(reason="not fetched (offline)", retryable=True)
    else:
        rec["reason"] = meta.get("reason") or f"wayback http {status}"
        if status is not None:
            rec["file"] = str(raw_file(ctx, url, "wayback"))
    feed = ctx.dir / "discover" / "feed.xml"
    fmeta = ctx.http.fetch(FEED, feed)
    feed_ok, fitems = False, []
    if fmeta and fmeta.get("status") == 200:
        try:
            fitems, feed_ok = feed_items(feed.read_bytes()), True
        except xml.etree.ElementTree.ParseError:
            ctx.http.invalidate(feed)
    if feed_ok and any(link == url for link, _, _ in fitems):
        data = feed.read_bytes()
        rec.update(state="ok", route="rss", raw_url=FEED, status=200, bytes=len(data), sha256=common.sha256(data),
                   fetched_at=fmeta.get("fetched_at"), file=str(feed))
        rec.pop("reason", None)
        rec.pop("retryable", None)
    elif not feed_ok:
        ctx.http.invalidate(feed)
        rec["retryable"] = True
    return rec


def convert_one(ctx, fetched, rec, entry):
    url = fetched["url"]
    rel = (rec or {}).get("path") or f"palantir/writing/blog/{file_name(url)}.md"
    tmp = ctx.dir / "tmp" / (file_name(url) + ".md")
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.unlink(missing_ok=True)
    args = argparse.Namespace(input=fetched["file"], url=url, out=str(tmp), date=ctx.date,
                              via="" if fetched.get("route") == "rss" else fetched.get("raw_url", ""),
                              rss=fetched.get("route") == "rss")
    with contextlib.redirect_stdout(io.StringIO()) as said:
        pages().blog(args)
    if not tmp.is_file():
        return {"state": "failed", "reason": said.getvalue().strip() or "no_post"}
    data = tmp.read_bytes()
    tmp.unlink()
    fm = common.front_matter(data)
    date = fm.get("date_published")
    return {"state": "ok", "rel": rel, "files": {rel: data}, "title": fm.get("title"), "kind": "blog",
            "date_published": date if date and re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) else None}


def compare(ctx, rec, conv):
    return common.compare_bodies(ctx, rec, conv)


def apply_plan(ctx, todo):
    converted = {c["url"]: c for c in common.read_jsonl(ctx.dir / "converted.jsonl")}
    knownrecs = known(ctx)
    adds, changes = [], []
    for e in todo:
        c = converted[e["url"]]
        data = (ctx.dir / "out" / c["rel"]).read_bytes()
        if e["state"] == "changed":
            changes.append((c["rel"], data))
            continue
        old = knownrecs.get(e["url"]) or {}
        adds.append({"rel": c["rel"], "data": data, "class": "writing", "source": e["url"], "title": c["title"],
                     "source_record": {"url": e["url"], "kind": "blog", "title": c["title"],
                                       "date_published": c["date_published"] or old.get("date"), "path": c["rel"]}})
    written = common.add_copies(ctx, ROOT, adds, sources="sources.jsonl") if adds else []
    written += common.replace_copies(ctx, ROOT, changes)
    written += common.fetch_log(ctx, ROOT, [e["url"] for e in todo])
    return written
