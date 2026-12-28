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
          lastmod is later than its copy date (undated copies are skipped unless --recheck). A page
          whose fetch ends at a copied URL is an alias of that copy (common.convert); one that ends at
          another known URL is excluded.
apply     a new page: anthropic/writing/<directory of its kind>/<slug>.md, its manifest record and its
          sources.jsonl record; a changed page: through tools/refresh.py --root anthropic.
"""
import json
import re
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


def _invalidate(ctx, dest):
    if ctx.http.offline:
        return
    dest = pathlib.Path(dest)
    dest.with_name(dest.name + ".meta.json").unlink(missing_ok=True)
    dest.unlink(missing_ok=True)


def _sitemap_urls(data):
    """Parse sitemap XML strictly, rejecting truncated XML and non-urlset roots (e.g. sitemapindex)."""
    try:
        root = xml.etree.ElementTree.fromstring(data)
    except xml.etree.ElementTree.ParseError as e:
        raise ValueError(f"invalid or truncated sitemap XML: {e}") from e
    if root.tag.rsplit("}", 1)[-1] != "urlset":
        raise ValueError(f"unexpected sitemap root element: {root.tag.rsplit('}', 1)[-1]}")
    out = []
    for elem in root:
        if elem.tag.rsplit("}", 1)[-1] != "url":
            continue
        loc = mod = None
        for child in elem:
            ctag = child.tag.rsplit("}", 1)[-1]
            if ctag == "loc" and child.text and child.text.strip():
                loc = child.text.strip()
            elif ctag == "lastmod" and child.text and child.text.strip():
                mod = child.text.strip()[:10]
        if loc:
            out.append((loc, mod))
    return out


def discover(ctx):
    if ctx.urls:
        items = []
        for raw_u in sorted(ctx.urls):
            p = urllib.parse.urlsplit(raw_u.split("#", 1)[0])
            u = urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path, p.query, ""))
            if p.query or not in_scope(u):
                raise SystemExit(f"anthropic --url: out of scope: {raw_u}")
            items.append({"url": u, "kind": guess_kind(u), "date": None, "title": None})
        return items
    items = []
    for sm in SITEMAPS:
        host = urllib.parse.urlsplit(sm).netloc
        sm_path = ctx.dir / "discover" / f"{host}-sitemap.xml"
        meta = ctx.http.fetch(sm, sm_path)
        if not meta or meta.get("status") != 200:
            _invalidate(ctx, sm_path)
            raise SystemExit(f"anthropic discover: {sm} gave {meta and meta.get('status')}; the listing would be incomplete")
        try:
            entries = _sitemap_urls(sm_path.read_bytes())
        except (OSError, ValueError) as e:
            _invalidate(ctx, sm_path)
            raise SystemExit(f"anthropic discover: {sm} {e}; the listing would be incomplete") from e
        in_sm = [(loc, lastmod) for loc, lastmod in entries if in_scope(loc)]
        if not in_sm:
            _invalidate(ctx, sm_path)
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
    dest = raw_file(ctx, url)
    meta = ctx.http.fetch(url, dest)
    if meta is None:
        return {"url": url, "state": "failed", "reason": "not fetched (offline)"}
    ok = meta.get("status") == 200 and meta.get("bytes")
    rec = {"url": url, "state": "ok" if ok else "failed", "status": meta.get("status"), "raw_url": url,
           "final": meta.get("final") or url, "route": "direct", "bytes": meta.get("bytes"),
           "sha256": meta.get("sha256"), "fetched_at": meta.get("fetched_at"), "file": str(dest)}
    if not ok:
        if meta.get("status") == 200 and not meta.get("bytes"):
            rec["reason"] = "empty body (http 200)"
            rec["retryable"] = True
            _invalidate(ctx, dest)
        else:
            rec["reason"] = meta.get("reason") or f"http {meta.get('status')}"
    return rec


def convert_one(ctx, fetched, rec, entry):
    url = fetched["url"]
    final = fetched.get("final") or url
    if not in_scope(final) and in_scope(final.rstrip("/")):
        final = final.rstrip("/")
    if final.rstrip("/") != url.rstrip("/"):
        if rec and rec.get("path"):
            return {"state": "failed", "reason": f"redirected to {final}"}
        if not in_scope(final):
            return {"state": "failed", "reason": f"redirected out of scope to {final}"}
        every_norm = {u.rstrip("/"): p for u, p in common.copy_urls(ctx.repo, ROOT)[0].items()}
        if final.rstrip("/") in every_norm:
            return {"state": "alias", "alias_of": every_norm[final.rstrip("/")],
                    "reason": f"redirects to {final}, a copied page"}
        known_norm = {k.rstrip("/") for k in known_urls(ctx)}
        if final.rstrip("/") in known_norm:
            return {"state": "excluded", "reason": f"redirects to {final}, a known page"}
    res = html().page(final, pathlib.Path(fetched["file"]).read_bytes(), ctx.date, fetched.get("route") or "direct")
    if res["state"] != "ok":
        return res
    if rec and rec.get("path"):
        rel = rec["path"]
    else:
        rel = f"anthropic/writing/{DIRS[res['kind']]}/{res['slug']}.md"
        taken = {r["path"] for r in common.read_jsonl(ctx.repo / "anthropic/index/manifest.jsonl")}
        rel = free_path(ctx, rel, taken)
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
    rel_counts = {}
    for e in todo:
        r = converted[e["url"]]["rel"]
        rel_counts[r] = rel_counts.get(r, 0) + 1
    fetched_by_url = {f["url"]: f for f in common.read_jsonl(ctx.dir / "fetched.jsonl")} \
        if any(v > 1 for v in rel_counts.values()) else {}

    def page_data(e, c, url):
        if rel_counts.get(c["rel"], 0) > 1:
            f = fetched_by_url[e["url"]]
            res = html().page(url, pathlib.Path(f["file"]).read_bytes(), ctx.date, f.get("route") or "direct")
            if res["state"] != "ok":
                raise RuntimeError(f"anthropic apply re-render failed for {e['url']}: {res.get('reason')}")
            return res["data"]
        return (ctx.dir / "out" / c["rel"]).read_bytes()

    adds, changes, groups = [], [], {}
    alias_by_rel = {}
    for e in todo:
        c = converted[e["url"]]
        if e["state"] == "changed":
            changes.append((c["rel"], page_data(e, c, c.get("canonical") or e["url"])))
            continue
        url = c.get("canonical") or e["url"]
        groups.setdefault(url.rstrip("/"), []).append(e)
    for ckey in sorted(groups):
        items = groups[ckey]
        items_sorted = sorted(items, key=lambda e: (
            e["url"] != (converted[e["url"]].get("canonical") or e["url"]),
            not in_scope(e["url"]),
            e["url"].endswith("/"),
            e["url"],
        ))
        primary_e = items_sorted[0]
        c = converted[primary_e["url"]]
        url = c.get("canonical") or primary_e["url"]
        data = page_data(primary_e, c, url)
        rel = free_path(ctx, c["rel"], taken)
        taken.add(rel)
        aliases = []
        for e in items:
            if e["url"] != url and e["url"] not in taken_urls and e["url"] not in aliases:
                aliases.append(e["url"])
                taken_urls.add(e["url"])
        taken_urls.add(url)
        adds.append({"rel": rel, "data": data, "class": "writing", "source": url, "title": c["title"],
                     "source_record": {"url": url, "kind": c["kind"], "title": c["title"],
                                       "date_published": c["date_published"], "path": rel}})
        alias_by_rel[rel] = aliases
    written = common.add_copies(ctx, ROOT, adds, sources="sources.jsonl") if adds else []
    if any(alias_by_rel.values()):
        mpath = ctx.repo / "anthropic/index/manifest.jsonl"
        mrows = common.read_jsonl(mpath)
        for r in mrows:
            als = alias_by_rel.get(r.get("path"))
            if als:
                r["aliases"] = list(dict.fromkeys(list(r.get("aliases") or []) + als))
        common.write_jsonl(mpath, mrows)
        if "anthropic/index/manifest.jsonl" not in written:
            written.append("anthropic/index/manifest.jsonl")
    written += common.replace_copies(ctx, ROOT, changes)
    written += common.fetch_log(ctx, ROOT, [e["url"] for e in todo] + logged_excluded(ctx))
    return written


def logged_excluded(ctx):
    return [c["url"] for c in common.read_jsonl(ctx.dir / "converted.jsonl") if c.get("state") == "excluded"]
