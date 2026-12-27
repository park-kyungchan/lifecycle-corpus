"""Source anthropic: Anthropic's writing, root anthropic/, records anthropic/index/sources.jsonl
(specs/anthropic.md R4, R5, R9; designs/anthropic.md).

discover  the sitemaps of www.anthropic.com (news, research and engineering posts, features, institute,
          model pages), claude.com (resource articles and guides with their chapters, customer stories)
          and claude.dev (blog), filtered to those places (SCOPE); a URL the collection or an earlier
          refresh found out of scope (anthropic/raw/fetch-logs/not-obtained.jsonl, refresh-*.jsonl) is
          excluded. Translations, changelog, webinars, marketplace and legal pages are outside SCOPE.
fetch     the page as served (no workaround needed).
convert   tools/refresh/anthropic_html.py, the collection's converter: the kind (a research post whose
          team is Engineering is an engineering post), the slug, the front matter, the Markdown.
diff      the body after the front matter; a copy is fetched again to compare when the sitemap's
          lastmod is later than its copy date (undated pages are skipped unless --recheck). A page
          whose fetch ends at a copied URL is an alias of that copy (common.convert); one that ends at
          another known URL is excluded.
apply     a new page: anthropic/writing/<directory of its kind>/<slug>.md, its manifest record and its
          sources.jsonl record; a changed page: through tools/refresh.py --root anthropic.
"""
import json
import re
import urllib.parse

import importlib.util
import pathlib
import sys

if "corpus_refresh_common" not in sys.modules:  # loaded alone, as in the tests
    _spec = importlib.util.spec_from_file_location("corpus_refresh_common", pathlib.Path(__file__).with_name("common.py"))
    sys.modules["corpus_refresh_common"] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(sys.modules["corpus_refresh_common"])
common = sys.modules["corpus_refresh_common"]

NAME = "anthropic"
ROOT = "anthropic"
COMPLETE = True  # the sitemaps list every page in SCOPE
RECHECK = True
SITEMAPS = ("https://www.anthropic.com/sitemap.xml", "https://claude.com/sitemap.xml", "https://claude.dev/sitemap.xml")
SCOPE = (
    re.compile(r"https://www\.anthropic\.com/(news|research|engineering|features|institute)/[^/]+"),
    re.compile(r"https://www\.anthropic\.com/claude-[a-z-]+-\d+-\d+(-and-[a-z-]+-\d+-\d+)*"),
    re.compile(r"https://claude\.com/resources/(articles|guides)/[^/]+(/[^/]+)?"),
    re.compile(r"https://claude\.com/customers/[^/]+"),
    re.compile(r"https://claude\.dev/blog/[^/]+/?"),
)
NOT_SCOPE = re.compile(r"https://www\.anthropic\.com/research/team/")
# (kind of sources.jsonl, its directory under anthropic/writing/), as ci/check_anthropic.py KINDS
DIRS = {"news": "news", "engineering": "engineering", "research": "research", "blog": "blog",
        "resource-article": "resources/articles", "resource-guide": "resources/guides",
        "customer-story": "resources/customer-stories", "academy": "academy", "other": "other"}


def html():
    return common.load("anthropic_html")


def in_scope(url):
    return any(p.fullmatch(url) for p in SCOPE) and not NOT_SCOPE.match(url)


def guess_kind(url):
    if "claude.dev/" in url:
        return "blog"
    for part, kind in (("/news/", "news"), ("/research/", "research"), ("/engineering/", "engineering"),
                       ("/resources/articles/", "resource-article"), ("/resources/guides/", "resource-guide"),
                       ("/customers/", "customer-story")):
        if part in url:
            return kind
    return "news" if re.search(r"anthropic\.com/claude-", url) else "other"


def discover(ctx):
    if ctx.urls:
        items = []
        for u in sorted(ctx.urls):
            if not in_scope(u):
                raise SystemExit(f"anthropic --url: out of scope: {u}")
            items.append({"url": u, "kind": guess_kind(u), "date": None, "title": None})
        return items
    items = []
    for sm in SITEMAPS:
        host = urllib.parse.urlsplit(sm).netloc
        meta = ctx.http.fetch(sm, ctx.dir / "discover" / f"{host}-sitemap.xml")
        if not meta or meta.get("status") != 200:
            ctx.http.invalidate(ctx.dir / "discover" / f"{host}-sitemap.xml")
            raise SystemExit(f"anthropic discover: {sm} gave {meta and meta.get('status')}; the listing would be incomplete")
        try:
            entries = common.sitemap_urls((ctx.dir / "discover" / f"{host}-sitemap.xml").read_bytes())
        except ValueError as e:
            ctx.http.invalidate(ctx.dir / "discover" / f"{host}-sitemap.xml")
            raise SystemExit(f"anthropic discover: {sm} {e}; the listing would be incomplete") from e
        in_sm = [(loc, lastmod) for loc, lastmod in entries if in_scope(loc)]
        if not in_sm:
            ctx.http.invalidate(ctx.dir / "discover" / f"{host}-sitemap.xml")
            raise SystemExit(f"anthropic discover: {sm} yielded no pages in scope; the listing would be incomplete")
        for loc, lastmod in in_sm:
            items.append({"url": loc, "kind": guess_kind(loc), "date": lastmod, "title": None})
    return items


def known(ctx):
    manifest = {r["path"]: r for r in common.read_jsonl(ctx.repo / "anthropic/index/manifest.jsonl")}
    return {r["url"]: {"path": r.get("path"), "kind": r.get("kind"), "title": r.get("title"),
                       "date": r.get("date_published"), "copied": (manifest.get(r.get("path")) or {}).get("copied")}
            for r in common.read_jsonl(ctx.repo / "anthropic/index/sources.jsonl")}


def excluded(ctx):
    logs = ctx.repo / "anthropic/raw/fetch-logs"
    out = {r["url"] for r in common.read_jsonl(logs / "not-obtained.jsonl") if r.get("url")}
    for f in sorted(logs.glob("refresh-*-anthropic.jsonl")) if logs.is_dir() else []:
        out |= {r["url"] for r in common.read_jsonl(f) if r.get("state") == "excluded"}
    return out


def wants_recheck(ctx, item, rec):
    return bool(item.get("date")) and (not rec.get("copied") or item["date"] > rec["copied"])


def raw_file(ctx, url):
    return ctx.dir / "raw" / (common.sha256(url.encode())[:20] + ".html")


def fetch_one(ctx, entry):
    url = entry["url"]
    meta = ctx.http.fetch(url, raw_file(ctx, url))
    if meta is None:
        return {"url": url, "state": "failed", "reason": "not fetched (offline)"}
    ok = meta.get("status") == 200 and meta.get("bytes")
    rec = {"url": url, "state": "ok" if ok else "failed", "status": meta.get("status"), "raw_url": url,
           "final": meta.get("final") or url, "route": "direct", "bytes": meta.get("bytes"),
           "sha256": meta.get("sha256"), "fetched_at": meta.get("fetched_at"), "file": str(raw_file(ctx, url))}
    if not ok:
        rec["reason"] = meta.get("reason") or f"http {meta.get('status')}"
        if meta.get("status") == 200 and not meta.get("bytes"):
            rec["retryable"] = True
    return rec


def convert_one(ctx, fetched, rec, entry):
    url = fetched["url"]
    final = fetched.get("final") or url
    if final != url:
        known = known_urls(ctx)
        if final in known:
            return {"state": "excluded", "reason": f"redirects to {final}, a known page"}
    res = html().page(final, pathlib.Path(fetched["file"]).read_bytes(), ctx.date, fetched.get("route") or "direct")
    if res["state"] != "ok":
        if "truncated html" in res.get("reason", ""):
            res["retryable"] = True
        return res
    if rec and rec.get("path"):
        rel = rec["path"]
    else:
        rel = f"anthropic/writing/{DIRS[res['kind']]}/{res['slug']}.md"
    return {"state": "ok", "rel": rel, "files": {rel: res["data"]}, "title": res["title"], "kind": res["kind"],
            "date_published": res["date_published"], "canonical": final}


def known_urls(ctx):
    return set(known(ctx))


def compare(ctx, rec, conv):
    return common.compare_bodies(ctx, rec, conv)


def free_path(ctx, rel, taken):
    """rel, or rel with -2, -3 ... before .md when a file or a record has it."""
    stem, i = rel[:-3], 2
    while rel in taken or (ctx.repo / rel).exists():
        rel = f"{stem}-{i}.md"
        i += 1
    return rel


def apply_plan(ctx, todo):
    converted = {c["url"]: c for c in common.read_jsonl(ctx.dir / "converted.jsonl")}
    manifest_rows = common.read_jsonl(ctx.repo / "anthropic/index/manifest.jsonl")
    taken = {r["path"] for r in manifest_rows}
    taken_urls = set()
    for r in manifest_rows:
        if r.get("class") in common.COPY_CLASSES:
            taken_urls |= {common.item_key(r)} | set(r.get("aliases") or [])
    adds, changes = [], []
    adds_by_canonical = {}
    copy_paths = {}
    for e in todo:
        c = converted[e["url"]]
        data = (ctx.dir / "out" / c["rel"]).read_bytes()
        if e["state"] == "changed":
            changes.append((c["rel"], data))
            copy_paths[e["url"]] = c["rel"]
            continue
        url = c.get("canonical") or e["url"]
        if url in adds_by_canonical:
            add = adds_by_canonical[url]
            if e["url"] != url and e["url"] not in taken_urls and e["url"] not in add["aliases"]:
                add["aliases"].append(e["url"])
                taken_urls.add(e["url"])
            copy_paths[e["url"]] = add["rel"]
            continue
        rel = free_path(ctx, c["rel"], taken)
        taken.add(rel)
        aliases = []
        if e["url"] != url and e["url"] not in taken_urls:
            aliases.append(e["url"])
            taken_urls.add(e["url"])
        taken_urls.add(url)
        add = {"rel": rel, "data": data, "class": "writing", "source": url, "title": c["title"],
               "aliases": aliases,
               "source_record": {"url": url, "kind": c["kind"], "title": c["title"],
                                 "date_published": c["date_published"], "path": rel}}
        adds.append(add)
        adds_by_canonical[url] = add
        copy_paths[e["url"]] = rel
    written = common.add_copies(ctx, ROOT, adds, sources="sources.jsonl") if adds else []
    written += common.replace_copies(ctx, ROOT, changes)
    written += common.fetch_log(ctx, ROOT, [e["url"] for e in todo] + logged_excluded(ctx), copy_paths=copy_paths)
    return written


def logged_excluded(ctx):
    return [c["url"] for c in common.read_jsonl(ctx.dir / "converted.jsonl") if c.get("state") == "excluded"]
