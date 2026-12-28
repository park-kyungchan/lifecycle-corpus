"""Source palantir-docs: the publisher's documentation under https://www.palantir.com/docs/ (pages,
monthly announcements, yearly release notes, REST API reference), root palantir/, records
palantir/index/pages.jsonl (specs/palantir.md R6, R20; specs/corpus.md R14, R16, R19).

discover  the sitemap of /docs/ lists at most 5,000 URLs, mostly translations, so the listing is the
          documentation's own navigation: each product's landing page (foundry, apollo, gotham) names
          its categories in navBarProps; each category's page holds, in sidebarNavProps, every page of
          the category. One request a category; then, for a section of which at least two known pages
          were not reached (the API reference, the Q&A, the code examples have sidebars of their own),
          the sidebar of such a page.
fetch     the page's HTML from www.palantir.com (no workaround needed), into
          <cache>/palantir-docs/raw/palantir/raw/pages/<path after /docs/>.html, the layout of
          tools/pages.py fetch.
convert   by tools/pages.py: the page's own Markdown (extract), the release notes (releases) or the API
          reference page with its raw JSON (api), the front matter of each with the date of the run.
diff      tools/pages.py compare (the body of the copy against the fetched page); every copy is
          fetched again to compare (RECHECK).
apply     a new page: its copy, its manifest record and its pages.jsonl record; a changed page: through
          tools/refresh.py (the API JSON file of a changed endpoint page rewritten with its record).
"""
import urllib.parse

import importlib.util
import pathlib
import sys

if "corpus_refresh_common" not in sys.modules:  # loaded alone, as in the tests
    _spec = importlib.util.spec_from_file_location("corpus_refresh_common", pathlib.Path(__file__).with_name("common.py"))
    sys.modules["corpus_refresh_common"] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(sys.modules["corpus_refresh_common"])
common = sys.modules["corpus_refresh_common"]

NAME = "palantir-docs"
ROOT = "palantir"
COMPLETE = True  # the navigation lists every page of the documentation
RECHECK = False  # delta-first: new and uncopied by default; --recheck checks all copies
BASE = "https://www.palantir.com/docs"
PRODUCTS = ("foundry", "apollo", "gotham")
SECTION_TRIES = 2  # pages of a section visited for its sidebar, at most
MIN_UNREACHED = 2  # a section is visited when this many of its known pages were not reached (one alone
                   # is a page taken out of the navigation: removed)
EXTRA_VISITS = 30


def pages():
    return common.load("pages_tool", common.REPO / "tools" / "pages.py")


def norm(href):
    """https://www.palantir.com/docs/<path>/ of a link of the navigation (relative to /docs, or absolute);
    None for a link elsewhere, with a query, or to a translation."""
    href = (href or "").split("#")[0]
    if not href or "?" in href:
        return None
    if href.startswith("/"):
        path = href
    else:
        u = urllib.parse.urlsplit(href)
        if u.netloc not in ("www.palantir.com", "palantir.com") or not u.path.startswith("/docs/"):
            return None
        path = u.path[len("/docs"):]
    path = "/" + path.strip("/") + "/"
    seg = path.strip("/").split("/")
    if seg[0] not in PRODUCTS or len(seg) < 2 or any(s in (".", "..") for s in seg):
        return None
    return BASE + path


def links(node, out):
    """(url, text) of every link {url, text} under node, in document order."""
    if isinstance(node, dict):
        link = node.get("link")
        if isinstance(link, dict) and isinstance(link.get("url"), str):
            out.append((link["url"], link.get("text") or ""))
        for v in node.values():
            links(v, out)
    elif isinstance(node, list):
        for v in node:
            links(v, out)
    return out


def section_of(url):
    if not url.startswith(BASE + "/"):
        return ""
    return "/".join(url[len(BASE) + 1:].strip("/").split("/")[:2])


def side_links(props):
    """The links of a page's side navigation: sidebarNavProps, else every other *nav* key but the bar."""
    if props.get("sidebarNavProps"):
        return links(props["sidebarNavProps"], [])
    out = []
    for k in sorted(props):
        if "nav" in k.lower() and k != "navBarProps":
            links(props[k], out)
    return out


def _invalidate(ctx, dest):
    if ctx.http.offline:
        return
    dest = pathlib.Path(dest)
    dest.with_name(dest.name + ".meta.json").unlink(missing_ok=True)
    dest.unlink(missing_ok=True)


def discover(ctx):
    """Every page the navigation lists: the categories of each product's bar, then, for a section of
    pages.jsonl that no category's sidebar reached (the API reference, the Q&A, the code examples), the
    sidebar of its first known page."""
    pp = pages()
    if ctx.urls:
        items = []
        for u in sorted(ctx.urls):
            nu = norm(u)
            if nu is None:
                raise SystemExit(f"palantir-docs --url: out of scope: {u}")
            items.append({"url": nu, "kind": section_of(nu).split("/")[0], "title": None, "date": None,
                          "section": section_of(nu)})
        return items
    found = {}
    queue = [f"{BASE}/{product}/" for product in PRODUCTS]
    done = set()

    def visit(url, allow_gone=False):
        done.add(url)
        own = url[len(BASE) + 1:].strip("/")
        dest = ctx.dir / "discover" / (own + ".html")
        meta = ctx.http.fetch(url, dest)
        if not meta or meta.get("status") != 200:
            if allow_gone and meta and meta.get("status") in (404, 410):
                ctx.say(f"  discover: {url} gave {meta['status']}; skipping removed section")
                return
            why = (meta or {}).get("reason") or f"http {meta and meta.get('status')}"
            _invalidate(ctx, dest)
            raise SystemExit(f"palantir-docs discover: {url} failed ({why}); the listing would be incomplete")
        final = meta.get("final") or url
        if (norm(final) or final).rstrip("/") != (norm(url) or url).rstrip("/"):
            if allow_gone:
                ctx.say(f"  discover: {url} redirected to {final}; skipping")
                return
            _invalidate(ctx, dest)
            raise SystemExit(f"palantir-docs discover: {url} redirected to {final}; the listing would be incomplete")
        props = pp.read_next_data(dest.read_bytes())
        if props is None:
            _invalidate(ctx, dest)
            raise SystemExit(f"palantir-docs discover: {url} returned 200 without __NEXT_DATA__; the listing would be incomplete")
        for href, _ in links(props.get("navBarProps"), []):
            u = norm(href)
            if u and u not in done and u not in queue:
                queue.append(u)
        for href, text in side_links(props):
            u = norm(href)
            if u:
                found.setdefault(u, {"url": u, "kind": section_of(u).split("/")[0], "title": text.strip() or None,
                                     "date": None, "section": section_of(u)})

    while queue:
        url = queue.pop(0)
        if url not in done:
            visit(url)
    if not found:
        raise SystemExit("palantir-docs discover: navigation yielded no pages; the listing would be incomplete")
    # a section whose known pages the categories did not reach: the sidebar of its first page not
    # reached (at most SECTION_TRIES pages a section, EXTRA_VISITS in all)
    manifest = {r["path"]: r for r in common.read_jsonl(ctx.repo / "palantir/index/manifest.jsonl")}
    known_urls = [
        r["url"] for r in common.read_jsonl(ctx.repo / "palantir/index/pages.jsonl")
        if in_scope(r["url"]) and (manifest.get(r["path"]) or {}).get("publisher_state") != "removed"
    ]
    tries, covered = {}, set()
    while sum(tries.values()) < EXTRA_VISITS:
        todo, unreached = {}, {}
        for u in known_urls:
            s = section_of(u)
            if u not in found:
                unreached[s] = unreached.get(s, 0) + 1
                if u not in done and tries.get(s, 0) < SECTION_TRIES:
                    todo.setdefault(s, u)
        todo = {s: u for s, u in todo.items() if unreached[s] >= MIN_UNREACHED}
        if not todo:
            break
        s = sorted(todo)[0]
        tries[s] = tries.get(s, 0) + 1
        visited = todo[s]
        before = set(found)
        visit(visited, allow_gone=True)
        added_in_s = {u for u in found if u not in before and section_of(u) == s}
        left = sum(1 for u in known_urls if u not in found and section_of(u) == s)
        if added_in_s and left < MIN_UNREACHED and not (left > 0 and added_in_s <= {visited}):
            covered.add(s)
    still_unreached = {}
    for u in known_urls:
        if u not in found:
            s = section_of(u)
            still_unreached[s] = still_unreached.get(s, 0) + 1
    ctx.incomplete_sections = sorted(
        {s for s in tries if s not in covered}
        | {s for s, n in still_unreached.items() if n >= MIN_UNREACHED}
    )
    return list(found.values())


def known(ctx):
    manifest = {r["path"]: r for r in common.read_jsonl(ctx.repo / "palantir/index/manifest.jsonl")}
    out = {}
    for r in common.read_jsonl(ctx.repo / "palantir/index/pages.jsonl"):
        m = manifest.get(r["path"]) if r.get("path") else None
        out[r["url"]] = {"path": r.get("path"), "kind": r["url"][len(BASE) + 1:].split("/")[0], "title": r.get("title"),
                         "section": r.get("section"), "markdown_sha256": (m or {}).get("markdown_sha256")}
    return out


def in_scope(url):
    return norm(url) == url


def wants_recheck(ctx, item, rec):
    return True


def raw_file(ctx, url):
    own = pages().page_path(url)
    if own is None:
        raise ValueError(f"invalid docs URL: {url}")
    return ctx.dir / "raw" / "palantir" / "raw" / "pages" / (own + ".html")


def fetch_one(ctx, entry):
    url = entry["url"]
    try:
        dest = raw_file(ctx, url)
    except ValueError as e:
        return {"url": url, "state": "failed", "reason": str(e)}
    meta = ctx.http.fetch(url, dest)
    if meta is None:
        return {"url": url, "state": "failed", "reason": "not fetched (offline)"}
    ok = meta.get("status") == 200 and meta.get("bytes")
    rec = {"url": url, "state": "ok" if ok else "failed", "status": meta.get("status"), "raw_url": url,
           "final": meta.get("final") or url, "bytes": meta.get("bytes"), "sha256": meta.get("sha256"),
           "fetched_at": meta.get("fetched_at"), "file": str(dest)}
    if not ok:
        if meta.get("status") == 200 and not meta.get("bytes"):
            rec["reason"] = "empty body (http 200)"
            rec["retryable"] = True
            _invalidate(ctx, dest)
        else:
            rec["reason"] = meta.get("reason") or f"http {meta.get('status')}"
    return rec


def convert_page(raw_bytes, own, date, copy_rel=None):
    """(copy_rel, {rel: bytes}, title, form) of a fetched page, by tools/pages.py; None without a copy."""
    pp = pages()
    page = pp.read_page(raw_bytes)
    if page is not None:
        markdown, title, slug = page
        trimmed = pp.slug_path(slug)
        if trimmed is None:
            return None
        rel = copy_rel or f"{pp.COPIES}/{trimmed}.md"
        return rel, {rel: (pp.front_matter(title, slug, date) + markdown).encode("utf-8")}, title, "markdown"
    rel = copy_rel or f"{pp.COPIES}/{own}.md"
    rn = pp.read_releases(raw_bytes)
    if rn is not None:
        body, title = rn
        return rel, {rel: (pp.front_matter(title, "/" + own + "/", date, note=pp.RELEASES_NOTE) + body).encode("utf-8")}, \
            title, "releases"
    api = pp.read_api(raw_bytes, rel)
    if api is not None:
        body, title, note, dump = api
        files = {rel: (pp.front_matter(title, "/" + own + "/", date, note=note) + body).encode("utf-8")}
        if dump is not None:
            files[pp.api_json_rel(rel)] = dump.encode("utf-8")
        return rel, files, title, "api"
    return None


def _path_owners(ctx):
    owners = {r["path"]: r["url"] for r in common.read_jsonl(ctx.repo / "palantir/index/pages.jsonl") if r.get("path")}
    for r in common.read_jsonl(ctx.repo / "palantir/index/manifest.jsonl"):
        p = r.get("path")
        if p and p not in owners:
            owners[p] = r.get("source") or p
    return owners


def convert_one(ctx, fetched, rec, entry):
    url = fetched["url"]
    final = fetched.get("final") or url
    url_n = norm(url) or url
    final_n = norm(final) or final
    if final_n.rstrip("/") != url_n.rstrip("/"):
        return {"state": "failed", "reason": f"redirected to {final}", "fail_run": True}
    own = pages().page_path(url)
    if own is None:
        return {"state": "failed", "reason": f"invalid docs URL: {url}"}
    f_path = pathlib.Path(fetched["file"])
    raw = f_path.read_bytes()
    res = convert_page(raw, own, ctx.date, (rec or {}).get("path"))
    if res is None:
        if pages().read_next_data(raw) is None:
            if not ctx.http.offline:
                f_path.with_name(f_path.name + ".meta.json").unlink(missing_ok=True)
            return {"state": "failed", "reason": "no_next_data (truncated or non-docs HTML)", "retryable": True}
        return {"state": "failed", "reason": "no_markdown (no Markdown, release notes or API page)"}
    rel, files, title, form = res
    claimed = getattr(ctx, "_claimed_paths", None)
    if claimed is None:
        claimed = _path_owners(ctx)
        ctx._claimed_paths = claimed
    owner = claimed.get(rel)
    if owner and owner != url:
        return {"state": "failed", "reason": f"path taken by {owner}", "fail_run": True}
    claimed[rel] = url
    return {"state": "ok", "rel": rel, "files": files, "title": title, "form": form,
            "body_sha256": common.sha256(common.body_of(files[rel]))}


def compare(ctx, rec, conv):
    state = pages().compare_one(str(ctx.repo), str(ctx.dir / "raw"), conv["url"], rec["path"], rec.get("markdown_sha256"))
    if state == "same":
        return "unchanged"
    if state == "differs":
        return "changed"
    return common.compare_bodies(ctx, rec, conv)


def apply_plan(ctx, todo):
    pp = pages()
    converted = {c["url"]: c for c in common.read_jsonl(ctx.dir / "converted.jsonl")}
    listed = {i["url"]: i for i in common.read_jsonl(ctx.dir / "discovered.jsonl")}
    adds, changes, extra_raw, failed, changed_urls = [], [], [], [], []
    existing_owners = _path_owners(ctx)
    seen_add_owners = {}
    for e in todo:
        c = converted[e["url"]]
        files = {rel: (ctx.dir / "out" / rel).read_bytes() for rel in c["written"]}
        if e["state"] == "changed":
            owner = existing_owners.get(c["rel"])
            if c["rel"] != e.get("path") or owner not in (None, e["url"]):
                failed.append((e["url"], owner or e.get("path") or "unknown"))
                continue
            changes.append((c["rel"], files[c["rel"]]))
            extra_raw += [(rel, data, e["url"], c["title"]) for rel, data in files.items() if rel != c["rel"]]
            changed_urls.append(e["url"])
        else:
            owner = existing_owners.get(c["rel"]) or seen_add_owners.get(c["rel"])
            if owner:
                failed.append((e["url"], owner))
                continue
            seen_add_owners[c["rel"]] = e["url"]
            adds.append({"rel": c["rel"], "data": files[c["rel"]], "class": "documentation", "source": e["url"],
                         "title": c["title"], "extra": {r: d for r, d in files.items() if r != c["rel"]}})
    written = common.add_copies(ctx, ROOT, adds) if adds else []
    written_set = set(written)
    for a in adds:
        if a["rel"] not in written_set:
            failed.append((a["source"], f"file on disk: {a['rel']}"))
    applied_urls = list(changed_urls) + [a["source"] for a in adds if a["rel"] in written_set]
    if adds:
        recs = {r["url"]: r for r in common.read_jsonl(ctx.repo / "palantir/index/pages.jsonl")}
        for a in adds:
            if a["rel"] in written_set:
                nav = listed.get(a["source"], {})
                recs[a["source"]] = {"url": a["source"], "section": nav.get("section") or section_of(a["source"]),
                                     "title": nav.get("title") or a["title"], "path": a["rel"]}
        common.write_jsonl(ctx.repo / "palantir/index/pages.jsonl", [recs[u] for u in sorted(recs, key=str.encode)])
        written.append("palantir/index/pages.jsonl")
    written += common.replace_copies(ctx, ROOT, changes)
    if extra_raw:  # the API JSON of a changed endpoint page: rewritten with its record
        rows = common.read_jsonl(ctx.repo / "palantir/index/manifest.jsonl")
        for rel, data, url, title in extra_raw:
            (ctx.repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (ctx.repo / rel).write_bytes(data)
            rows = [r for r in rows if r["path"] != rel]
            rows.append({"path": rel, "sha256": common.sha256(data), "class": "raw", "source": url,
                         "copied": ctx.date, "title": title, "former": []})
            written.append(rel)
        rows.sort(key=lambda r: r["path"].encode())
        common.write_jsonl(ctx.repo / "palantir/index/manifest.jsonl", rows)
    if applied_urls:
        written += common.fetch_log(ctx, ROOT, applied_urls)
    if failed:
        ctx._apply_failed = failed
        common.report(ctx, "apply", {
            "failed": [f"{u} ({o})" if o.startswith("file on disk:") else f"{u} (path taken by {o})" for u, o in failed]
        })
    return written
