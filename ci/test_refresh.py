"""tools/refresh_all.py and tools/refresh/ on invented fixtures, without network (specs/refresh.md).

A stand-in for curl answers each URL from a dictionary; the repository a test refreshes is a scratch
tree (the invented fixture ci/fixtures/anthropic/valid, or a few files made here), never this one.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFRESH = ROOT / "tools" / "refresh"


def load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


common = load("corpus_refresh_common", REFRESH / "common.py")
refresh_all = load("refresh_all_under_test", ROOT / "tools" / "refresh_all.py")
docs = common.load("palantir_docs")
blog = common.load("palantir_blog")
talks = common.load("palantir_talks")
anthropic = common.load("anthropic")
youtube = common.load("youtube")
DATE = "2026-12-05"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def next_page(props):
    return ('<html><head></head><body><script id="__NEXT_DATA__" type="application/json">'
            + json.dumps({"props": {"pageProps": props}}) + "</script></body></html>").encode()


def link(url, text):
    return {"type": "pageLink", "link": {"type": "urlLink", "text": text, "url": url}}


class Web:
    """A stand-in for curl: url -> (status, body); every call recorded."""

    def __init__(self, pages):
        self.pages = dict(pages)
        self.calls = []

    def __call__(self, url):
        self.calls.append(url)
        if url in self.pages:
            status, body = self.pages[url]
            return status, url, "text/html", body if isinstance(body, bytes) else body.encode()
        return 404, url, "text/html", b"not found"


def write(root, rel, data):
    f = pathlib.Path(root) / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data if isinstance(data, bytes) else data.encode())


def tree(root):
    return {str(p.relative_to(root)): sha(p.read_bytes()) for p in sorted(pathlib.Path(root).rglob("*")) if p.is_file()}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.repo = self.tmp / "repo"
        self.cache = self.tmp / "cache"
        self.repo.mkdir()

    def ctx(self, source, web, **kw):
        lines = []
        http = common.Http(self.cache / "http", get=web)
        c = common.Ctx(source, self.repo, self.cache, http=http, date=DATE, out=lines.append, **kw)
        c.dir.mkdir(parents=True, exist_ok=True)
        return c, lines

    def run_all(self, argv, web):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = refresh_all.main(["--cache", str(self.cache), "--date", DATE] + argv, repo=self.repo,
                                    http=common.Http(self.cache / "http", get=web))
        return code, out.getvalue()


# ---------------------------------------------------------------- fixtures: Palantir documentation

DOCS = "https://www.palantir.com/docs"


def docs_site():
    bar = {"items": [{"type": "pageGroup", "pages": [
        {"type": "dropdownNavLink", "id": "ontology", "link": {"type": "urlLink", "text": "Ontology", "url": "/foundry/ontology/overview/"}}]}]}
    side = {"items": [link("/foundry/ontology/overview/", "Overview"), link("/foundry/ontology/objects/", "Objects"),
                      {"type": "section", "items": [link("/foundry/ontology/links/", "Links")]}]}
    page = lambda md, title, slug, **extra: next_page(dict(navBarProps=bar, sidebarNavProps=side, markdown=md,
                                                           metadata={"data": {"pageTitle": title, "slug": slug}}, **extra))
    empty_page = lambda slug, title: next_page(dict(navBarProps={"items": []}, sidebarNavProps={"items": []},
                                                    markdown=f"# {title}\n", metadata={"data": {"pageTitle": title, "slug": slug}}))
    return {
        DOCS + "/foundry/": (200, page("# Foundry\n", "Foundry", "/foundry/")),
        DOCS + "/apollo/": (200, empty_page("/apollo/", "Apollo")),
        DOCS + "/gotham/": (200, empty_page("/gotham/", "Gotham")),
        DOCS + "/foundry/ontology/overview/": (200, page("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview",
                                                         "/foundry/ontology/overview/")),
        DOCS + "/foundry/ontology/objects/": (200, page("# Objects\n\nObjects, changed.\n", "Documentation | Ontology > Objects",
                                                        "/foundry/ontology/objects/")),
        DOCS + "/foundry/ontology/links/": (200, page("# Links\n", "Documentation | Ontology > Links", "/foundry/ontology/links/")),
    }


def docs_repo(repo):
    pp = docs.pages()
    copies = {"overview": ("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview"),
              "objects": ("# Objects\n\nObjects.\n", "Documentation | Ontology > Objects"),
              "gone": ("# Gone\n", "Documentation | Ontology > Gone")}
    pages, manifest = [], []
    for name, (md, title) in copies.items():
        rel = f"palantir/docs/foundry/ontology/{name}.md"
        data = (pp.front_matter(title, f"/foundry/ontology/{name}/", "2026-11-01") + md).encode()
        write(repo, rel, data)
        url = f"{DOCS}/foundry/ontology/{name}/"
        pages.append({"url": url, "section": "foundry/ontology", "title": name, "path": rel})
        manifest.append({"path": rel, "sha256": sha(data), "class": "documentation", "source": url,
                         "copied": "2026-11-01", "title": title, "former": []})
    write(repo, "palantir/index/pages.jsonl", common.dump_jsonl(pages))
    write(repo, "palantir/index/manifest.jsonl", common.dump_jsonl(sorted(manifest, key=lambda r: r["path"])))


class TestEntryPoint(Base):
    # R1
    def test_usage_refuses_an_unknown_source_and_a_cache_inside_the_repository(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.cache), "--source", "nowhere"], repo=self.repo)
            self.assertEqual(e.exception.code, 2)
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.repo / "cache")], repo=self.repo)
            self.assertEqual(e.exception.code, 2)
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.cache), "--step", "apply"], repo=self.repo)
            self.assertEqual(e.exception.code, 2)

    # R2
    def test_dry_run_fetches_only_the_listing_writes_nothing_in_the_repository_and_reports_the_delta(self):
        docs_repo(self.repo)
        before = tree(self.repo)
        web = Web(docs_site())
        code, out = self.run_all(["--source", "palantir-docs", "--dry-run", "--show", "1"], web)
        self.assertEqual(code, 0)
        self.assertEqual(tree(self.repo), before)
        page_urls = [u for u in web.calls if "/ontology/" in u and u != DOCS + "/foundry/ontology/overview/"]
        self.assertEqual(page_urls, [])  # the category page is the listing; no other page fetched
        self.assertIn("palantir-docs diff (dry run): new 1, removed 1", out)
        self.assertIn("  new: " + DOCS + "/foundry/ontology/links/", out)
        self.assertIn("palantir-docs fetch (dry run): to fetch 1", out)
        self.assertIn("palantir-docs: new 1, changed 0, removed 1; not compared: 2; 0 files written", out)
        self.assertTrue(out.rstrip().endswith("check: not run (nothing applied)"))
        code_r, out_r = self.run_all(["--source", "palantir-docs", "--dry-run", "--recheck", "--show", "1"], web)
        self.assertEqual(code_r, 0)
        self.assertIn("palantir-docs diff (dry run): new 1, recheck 2, removed 1", out_r)
        self.assertIn("  recheck: ... 1 more", out_r)
        self.assertIn("palantir-docs fetch (dry run): to fetch 3", out_r)
        self.assertIn("palantir-docs: new 1, changed 0, removed 1; recheck 2; 0 files written", out_r)

    # R3, R4
    def test_a_run_from_the_same_cache_is_identical_and_fetches_nothing_again(self):
        docs_repo(self.repo)
        web = Web(docs_site())
        self.run_all(["--source", "palantir-docs"], web)
        plan = (self.cache / "palantir-docs" / "plan.jsonl").read_bytes()
        n = len(web.calls)
        _, out2 = self.run_all(["--source", "palantir-docs"], web)
        self.assertEqual(len(web.calls), n)
        self.assertEqual((self.cache / "palantir-docs" / "plan.jsonl").read_bytes(), plan)
        _, out3 = self.run_all(["--source", "palantir-docs"], web)
        strip = lambda s: re.sub(r"; [0-9]+ s$", "", s, flags=re.M)
        self.assertEqual(strip(out2), strip(out3))


class TestHttp(Base):
    # R5
    def test_robots_txt_is_read_first_and_obeyed_and_one_host_waits(self):
        web = Web({"https://a.example/robots.txt": (200, "User-agent: *\nDisallow: /private/\n"),
                   "https://a.example/ok": (200, "fine")})
        http = common.Http(self.cache / "http", get=web)
        self.assertEqual(http.fetch("https://a.example/ok", self.cache / "ok")["status"], 200)
        refused = http.fetch("https://a.example/private/x", self.cache / "x")
        self.assertIsNone(refused["status"])
        self.assertEqual(web.calls, ["https://a.example/robots.txt", "https://a.example/ok"])
        down = Web({"https://b.example/robots.txt": (503, "")})
        http = common.Http(self.cache / "http2", get=down)
        self.assertIsNone(http.fetch("https://b.example/page", self.cache / "p")["status"])  # unreachable: nothing
        none = Web({"https://c.example/page": (200, "x")})
        http = common.Http(self.cache / "http3", get=none)
        self.assertEqual(http.fetch("https://c.example/page", self.cache / "q")["status"], 200)  # 404: all allowed
        slept = []
        http = common.Http(self.cache / "http4", get=None, pause=1.0)
        http.last["d.example"] = common.time.monotonic()
        real = common.time.sleep
        common.time.sleep = slept.append
        try:
            http.wait("d.example")
        finally:
            common.time.sleep = real
        self.assertTrue(slept and 0 < slept[0] <= 1.0)
        self.assertNotRegex(common.USER_AGENT, r"@|github|/home|/root")


class TestDiff(Base):
    # R6, R7
    def test_each_state_and_the_order_and_limit_of_the_fetch(self):
        class Source:
            NAME, COMPLETE, RECHECK = "fake", True, True

            @staticmethod
            def known(ctx):
                return {"https://x.example/copied": {"path": "c.md"}, "https://x.example/uncopied": {"path": None},
                        "https://x.example/gone": {"path": "g.md"}, "https://y.example/other": {"path": "o.md"},
                        "https://x.example/same": {"path": "s.md"}, "https://x.example/stale": {"path": "t.md"}}

            @staticmethod
            def excluded(ctx):
                return {"https://x.example/listing"}

            in_scope = staticmethod(lambda u: u.startswith("https://x.example/"))
            wants_recheck = staticmethod(lambda ctx, item, rec: item["url"].endswith("stale"))
            compare = staticmethod(lambda ctx, rec, conv: "unchanged" if rec["path"] == "s.md" else "changed")

        ctx, lines = self.ctx(Source, Web({}))
        common.write_jsonl(ctx.dir / "discovered.jsonl", [{"url": f"https://x.example/{n}"} for n in
                                                          ("copied", "uncopied", "new", "listing", "same", "stale", "broken")])
        common.write_jsonl(ctx.dir / "converted.jsonl", [
            {"url": "https://x.example/copied", "state": "ok", "rel": "c.md"},
            {"url": "https://x.example/same", "state": "ok", "rel": "s.md"},
            {"url": "https://x.example/broken", "state": "failed", "reason": "no_markdown"}])
        plan = {e["url"].rsplit("/", 1)[1]: e["state"] for e in common.diff(ctx)}
        self.assertEqual(plan, {"copied": "changed", "uncopied": "uncopied", "new": "new", "listing": "excluded",
                                "same": "unchanged", "stale": "recheck", "gone": "removed", "other": "unlisted",
                                "broken": "failed"})
        self.assertEqual(lines[0], "fake diff: new 1, changed 1, unchanged 1, recheck 1, uncopied 1, removed 1, "
                                   "unlisted 1, excluded 1, failed 1")
        fetched = []
        Source.fetch_one = staticmethod(lambda ctx, e: fetched.append(e["url"]) or {"url": e["url"], "state": "ok"})
        ctx.limit = 2
        common.fetch(ctx)
        self.assertEqual(fetched, ["https://x.example/new", "https://x.example/uncopied"])


class TestPalantirDocs(Base):
    # R8, R9
    def test_discover_walks_the_navigation_and_the_diff_compares_the_body_of_the_page(self):
        docs_repo(self.repo)
        ctx, lines = self.ctx(docs, Web(docs_site()), recheck=True)
        found = {i["url"]: i for i in common.discover(ctx)}
        self.assertEqual(sorted(found), [DOCS + "/foundry/ontology/links/", DOCS + "/foundry/ontology/objects/",
                                         DOCS + "/foundry/ontology/overview/"])
        self.assertEqual(found[DOCS + "/foundry/ontology/links/"]["section"], "foundry/ontology")
        common.diff(ctx)
        common.fetch(ctx)
        common.convert(ctx)
        plan = {e["url"].rsplit("/", 2)[1]: e["state"] for e in common.diff(ctx)}
        self.assertEqual(plan, {"links": "new", "objects": "changed", "overview": "unchanged", "gone": "removed"})
        out = (ctx.dir / "out" / "palantir/docs/foundry/ontology/links.md").read_bytes()
        self.assertTrue(out.startswith(b'---\ntitle: "Documentation | Ontology > Links"\n'))
        self.assertIn(b'date_copied: "2026-12-05"\n', out)
        self.assertTrue(out.endswith(b"---\n# Links\n"))

    # R12, R13
    def test_apply_adds_the_new_page_with_its_records_and_replaces_the_changed_one(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        ctx, lines = self.ctx(docs, Web(docs_site()), recheck=True)
        for step in ("discover", "diff", "fetch", "convert", "diff"):
            common.STEPS[step](ctx)
        old = (self.repo / "palantir/docs/foundry/ontology/objects.md").read_bytes()
        written = common.apply(ctx)
        new_rel = "palantir/docs/foundry/ontology/links.md"
        self.assertEqual((self.repo / new_rel).read_bytes(), (ctx.dir / "out" / new_rel).read_bytes())
        pages = {r["url"]: r for r in common.read_jsonl(self.repo / "palantir/index/pages.jsonl")}
        self.assertEqual(pages[DOCS + "/foundry/ontology/links/"],
                         {"url": DOCS + "/foundry/ontology/links/", "section": "foundry/ontology", "title": "Links",
                          "path": new_rel})
        kept = f"palantir/raw/superseded/docs/foundry/ontology/objects@{sha(old)[:12]}.md"
        self.assertEqual((self.repo / kept).read_bytes(), old)
        self.assertIn(b"Objects, changed.", (self.repo / "palantir/docs/foundry/ontology/objects.md").read_bytes())
        self.assertTrue((self.repo / "palantir/docs/foundry/ontology/gone.md").is_file())  # removed: kept
        self.assertIn(f"palantir-docs apply: add 1, removed (kept, a reviewer decides) 1, replace 1"
                      f" ({len(set(written))} files written)", lines)
        sums = (self.repo / "SHA256SUMS").read_text()
        for rel in (new_rel, kept, "palantir/index/pages.jsonl", "palantir/index/changes.jsonl",
                    f"palantir/raw/fetch-logs/refresh-{DATE}-palantir-docs.jsonl"):
            self.assertIn(f"  {rel}\n", sums)


class TestPalantirBlog(Base):
    POST = "https://blog.palantir.com/a-new-post-0123456789ab"
    OLD = "https://blog.palantir.com/an-old-post-ba9876543210"

    def site(self, wayback=True):
        article = ('<html><head><script type="application/ld+json">{"datePublished": "2026-12-01T10:00:00Z"}</script></head>'
                   '<body><article><h1 data-testid="storyTitle" id="a1">A New Post</h1>'
                   '<p id="b2">The body of the post.</p></article></body></html>')
        feed = ('<?xml version="1.0"?><rss xmlns:content="http://purl.org/rss/1.0/modules/content/" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><item><title>A New Post</title>'
                f'<link>{self.POST}?source=rss</link><dc:creator>Palantir</dc:creator>'
                '<pubDate>Tue, 01 Dec 2026 10:00:00 GMT</pubDate>'
                '<content:encoded><![CDATA[<p>The body of the post.</p>]]></content:encoded></item></channel></rss>')
        sitemap = ('<?xml version="1.0"?><urlset><url><loc>https://blog.palantir.com/tagged/ai</loc></url>'
                   f'<url><loc>{self.POST}</loc><lastmod>2026-12-01</lastmod></url>'
                   f'<url><loc>{self.OLD}</loc><lastmod>2020-01-01</lastmod></url></urlset>')
        pages = {blog.SITEMAP: (200, sitemap), blog.FEED: (200, feed)}
        if wayback:
            pages["https://web.archive.org/web/2026id_/" + self.POST] = (200, article)
        return pages

    def repo_with_old_post(self):
        rel = "palantir/writing/blog/an-old-post-ba9876543210.md"
        write(self.repo, rel, "---\ntitle: \"An Old Post\"\n---\n# An Old Post\n")
        write(self.repo, "palantir/index/sources.jsonl", common.dump_jsonl([
            {"url": self.OLD, "kind": "blog", "title": "An Old Post", "date_published": "2020-01-01", "path": rel},
            {"url": "https://www.palantir.com/site", "kind": "site", "title": "x", "date_published": None, "path": None}]))

    # R10
    def test_a_new_post_is_read_from_the_wayback_id_form_and_named_as_the_collection_named_them(self):
        self.repo_with_old_post()
        web = Web(self.site())
        ctx, _ = self.ctx(blog, web)
        for step in ("discover", "diff", "fetch", "convert", "diff"):
            common.STEPS[step](ctx)
        self.assertIn("https://web.archive.org/web/2026id_/" + self.POST, web.calls)
        self.assertFalse(any(u.startswith(self.POST) for u in web.calls))  # the post itself: never
        plan = {e["url"]: e for e in common.read_jsonl(ctx.dir / "plan.jsonl")}
        self.assertEqual(plan[self.POST]["state"], "new")
        self.assertEqual(plan[self.POST]["copy"], "palantir/writing/blog/a-new-post-0123456789ab.md")
        data = (ctx.dir / "out" / plan[self.POST]["copy"]).read_bytes()
        self.assertIn(b'raw_url: "https://web.archive.org/web/2026id_/' + self.POST.encode(), data)
        self.assertIn(b"The body of the post.", data)
        self.assertEqual(blog.file_name("https://blog.palantir.com/au-del%C3%A0-de-lanonymisation-no-3-b0af71e4c980"),
                         "au-dela-de-lanonymisation-no-3-b0af71e4c980")

    def test_a_post_without_a_snapshot_is_read_from_the_feed(self):
        self.repo_with_old_post()
        ctx, _ = self.ctx(blog, Web(self.site(wayback=False)))
        for step in ("discover", "diff", "fetch", "convert"):
            common.STEPS[step](ctx)
        rec = common.read_jsonl(ctx.dir / "fetched.jsonl")[0]
        self.assertEqual((rec["route"], rec["state"]), ("rss", "ok"))
        conv = common.read_jsonl(ctx.dir / "converted.jsonl")[0]
        self.assertIn(b"medium rss content:encoded", (ctx.dir / "out" / conv["rel"]).read_bytes())


ARTICLE = ('<html><head><title>x</title><script type="application/ld+json">'
           '{"@type": "NewsArticle", "headline": "Widget Eight", "datePublished": "2026-12-02T00:00:00.000Z"}'
           '</script></head><body><main><article class="abcdef_Article x"><h1>Widget Eight</h1>'
           '<p>We are introducing <strong>Widget Eight</strong>.</p></article></main></body></html>')
LISTING = '<html><body><main><h1>News</h1><p>All the news.</p></main></body></html>'


class TestAnthropic(Base):
    NEWS = "https://www.anthropic.com/news/widget-eight"

    def site(self):
        sm = ('<?xml version="1.0"?><urlset>'
              f'<url><loc>{self.NEWS}</loc><lastmod>2026-12-02T00:00:00.000Z</lastmod></url>'
              '<url><loc>https://www.anthropic.com/news/models</loc></url>'
              '<url><loc>https://www.anthropic.com/news/tagged</loc></url>'
              '<url><loc>https://www.anthropic.com/legal/terms</loc></url>'
              '<url><loc>https://www.anthropic.com/research/team/alignment</loc></url></urlset>')
        return {anthropic.SITEMAPS[0]: (200, sm),
                anthropic.SITEMAPS[1]: (200, "<urlset><url><loc>https://claude.com/customers/stub-keep</loc></url></urlset>"),
                anthropic.SITEMAPS[2]: (200, "<urlset><url><loc>https://claude.dev/blog/stub-keep/</loc></url></urlset>"),
                self.NEWS: (200, ARTICLE),
                "https://www.anthropic.com/news/tagged": (200, LISTING)}

    def fixture(self):
        shutil.copytree(ROOT / "ci" / "fixtures" / "anthropic" / "valid", self.repo, dirs_exist_ok=True)
        (self.repo / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py"):
            shutil.copy2(ROOT / "ci" / name, self.repo / "ci" / name)
        write(self.repo, "anthropic/raw/fetch-logs/not-obtained.jsonl",
              '{"url": "https://www.anthropic.com/news/models", "reason": "out of scope: listing page"}\n'
              '{"url": "https://claude.com/customers/stub-keep", "reason": "fixture stub"}\n'
              '{"url": "https://claude.dev/blog/stub-keep/", "reason": "fixture stub"}\n')
        rows = common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
        rows.append({"path": "anthropic/raw/fetch-logs/not-obtained.jsonl",
                     "sha256": sha((self.repo / "anthropic/raw/fetch-logs/not-obtained.jsonl").read_bytes()),
                     "class": "raw", "source": None, "copied": None, "title": None, "former": []})
        common.write_jsonl(self.repo / "anthropic/index/manifest.jsonl", sorted(rows, key=lambda r: r["path"]))
        write(self.repo, "check", "#!/bin/sh\nset -eu\ncd \"$(dirname \"$0\")\"\npython3 -I -B ci/check_anthropic.py\necho \"check: ok\"\n")
        (self.repo / "check").chmod(0o755)
        subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", "--render"], cwd=self.repo, capture_output=True)
        write(self.repo, "SHA256SUMS", "".join(f"{h}  {p}\n" for p, h in sorted(tree(self.repo).items()) if p != "SHA256SUMS"))

    # R11
    def test_scope_exclusions_and_recheck_by_lastmod(self):
        self.assertTrue(anthropic.in_scope(self.NEWS))
        self.assertFalse(anthropic.in_scope("https://www.anthropic.com/legal/terms"))
        self.assertFalse(anthropic.in_scope("https://www.anthropic.com/research/team/alignment"))
        self.assertFalse(anthropic.in_scope("https://claude.com/ko/customers/acme"))
        self.assertTrue(anthropic.in_scope("https://claude.com/resources/guides/a-guide/a-chapter"))
        self.assertTrue(anthropic.wants_recheck(None, {"date": "2026-12-02"}, {"copied": "2026-12-01"}))
        self.assertFalse(anthropic.wants_recheck(None, {"date": "2026-11-30"}, {"copied": "2026-12-01"}))
        self.assertFalse(anthropic.wants_recheck(None, {"date": None}, {"copied": "2026-12-01"}))
        res = anthropic.html().page(self.NEWS, ARTICLE.encode(), DATE)
        self.assertEqual((res["kind"], res["slug"], res["date_published"]), ("news", "widget-eight", "2026-12-02"))
        self.assertTrue(res["data"].startswith(
            b'---\ntitle: "Widget Eight"\nurl: https://www.anthropic.com/news/widget-eight\nkind: news\n'
            b'date_published: "2026-12-02"\ndate_copied: 2026-12-05\nroute: direct\n---\n\n# Widget Eight\n'))
        self.assertEqual(anthropic.html().page("https://www.anthropic.com/news/tagged", LISTING.encode(), DATE)["state"],
                         "excluded")

    # R11
    def test_a_page_of_several_models_is_in_scope_and_is_news(self):
        for slug in ("claude-widget-5-5", "claude-widget-5-6-and-gadget-5-6"):
            url = "https://www.anthropic.com/" + slug
            self.assertTrue(anthropic.in_scope(url), url)
            self.assertEqual(anthropic.html().kind_of(url, "", {}), "news")
        self.assertFalse(anthropic.in_scope("https://www.anthropic.com/claude-widget-5-6-and-gadget"))

    # R11
    def test_a_chart_drawn_only_in_svg_gives_its_label(self):
        svg = '<svg aria-hidden="true"><text>98</text></svg>'
        chart = f'<div role="img" aria-label="Widget won 98 of  100 games">{svg}</div>'
        md = lambda h: anthropic.html().to_md(anthropic.html().parse(h), "https://claude.dev/blog/x/")[0]
        self.assertEqual(md(f"<figure>{chart}<figcaption>Games</figcaption></figure>"),
                         "[Figure: Widget won 98 of 100 games]\n\n*Games*\n")
        self.assertEqual(md(f"<div>{chart}</div><p>Text</p>"), "Text\n")  # an icon outside a figure stays out
        self.assertEqual(md('<figure><div role="img" aria-label="Label"><p>Told</p></div></figure>'), "Told\n")

    # R12, R17
    def test_apply_adds_the_copy_its_records_and_sums_then_renders_and_checks(self):
        self.fixture()
        code, out = self.run_all(["--source", "anthropic", "--apply"], Web(self.site()))
        self.assertEqual(code, 0)
        rel = "anthropic/writing/news/widget-eight.md"
        self.assertTrue((self.repo / rel).is_file())
        src = {r["url"]: r for r in common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")}
        self.assertEqual(src[self.NEWS], {"url": self.NEWS, "kind": "news", "title": "Widget Eight",
                                          "date_published": "2026-12-02", "path": rel})
        man = {r["path"]: r for r in common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")}
        self.assertEqual((man[rel]["class"], man[rel]["copied"], man[rel]["source"]), ("writing", DATE, self.NEWS))
        log = common.read_jsonl(self.repo / f"anthropic/raw/fetch-logs/refresh-{DATE}-anthropic.jsonl")
        self.assertEqual({r["url"]: r["state"] for r in log},
                         {self.NEWS: "ok", "https://www.anthropic.com/news/tagged": "excluded"})
        sums = dict(reversed(line.split("  ", 1)) for line in (self.repo / "SHA256SUMS").read_text().splitlines())
        self.assertEqual(sums[rel], sha((self.repo / rel).read_bytes()))
        self.assertIn("anthropic: new 1, changed 0, removed 0; excluded 4, failed 1, unlisted 4; 4 files written", out)
        self.assertIn("anthropic convert: excluded 1, converted 1", out)
        self.assertIn("render anthropic: exit 0", out)
        self.assertTrue(out.rstrip().endswith("check: not run (run ap check or GitHub rust)"), out[-500:])
        chk = subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(chk.returncode, 0, chk.stdout + chk.stderr)
        # the same cache after the apply: the new copy is unchanged, the listing page excluded
        code, out = self.run_all(["--source", "anthropic", "--dry-run"], Web(self.site()))
        self.assertIn("anthropic diff (dry run): unchanged 1, unlisted 4, excluded 4, failed 1", out)
        # a new cache: the listing page is excluded by the fetch log of the apply
        shutil.rmtree(self.cache)
        code, out = self.run_all(["--source", "anthropic", "--dry-run"], Web(self.site()))
        self.assertIn("anthropic diff (dry run): uncopied 1, unlisted 4, excluded 4", out)

    # R13, R14
    def test_a_changed_copy_is_replaced_through_tools_refresh_py_with_root_anthropic(self):
        self.fixture()
        rel = "anthropic/writing/resources/customer-stories/acme.md"
        old = (self.repo / rel).read_bytes()
        ctx, lines = self.ctx(anthropic, Web({}))
        url = "https://site.example.org/customers/acme"
        new = old + b"\nA correction.\n"
        write(ctx.dir / "out", rel, new)
        common.write_jsonl(ctx.dir / "plan.jsonl", [{"url": url, "state": "changed", "path": rel, "copy": rel}])
        common.write_jsonl(ctx.dir / "converted.jsonl", [{"url": url, "state": "ok", "rel": rel, "written": [rel]}])
        common.write_jsonl(ctx.dir / "fetched.jsonl", [{"url": url, "state": "ok", "file": "/x"}])
        written = common.apply(ctx)
        kept = f"anthropic/raw/superseded/writing/resources/customer-stories/acme@{sha(old)[:12]}.md"
        self.assertEqual((self.repo / rel).read_bytes(), new)
        self.assertEqual((self.repo / kept).read_bytes(), old)
        self.assertIn(kept, written)
        change = common.read_jsonl(self.repo / "anthropic/index/changes.jsonl")
        self.assertEqual(change, [{"path": rel, "old_sha": sha(old), "new_sha": sha(new), "date": DATE}])
        done = subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", "--render"], cwd=self.repo,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-800:])
        # the command line form
        write(self.repo, "new.md", new + b"Again.\n")
        tool = load("refresh_tool_under_test", ROOT / "tools" / "refresh.py")
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(tool.main(["--root", "anthropic", rel, str(self.repo / "new.md"), "--date", DATE],
                                       base=self.repo), 0)
        self.assertRegex(said.getvalue(), r"^refresh: anthropic/writing/resources/customer-stories/acme.md [0-9a-f]{12} -> [0-9a-f]{12}\n$")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tool.main(["--root", "nowhere", rel, "new.md"], base=self.repo), 2)


class TestTalks(Base):
    # R15
    def test_new_videos_of_talk_playlists_are_reported_and_nothing_is_written(self):
        def page(entries):
            return f"<script>var ytInitialData = {json.dumps({'contents': entries})};</script>"
        lists = page([{"lockupViewModel": {"contentId": "PLtalks", "contentType": "LOCKUP_CONTENT_TYPE_PLAYLIST",
                                           "metadata": {"lockupMetadataViewModel": {"title": {"content": "AIPCon 12 | 2027"}}}}},
                      {"lockupViewModel": {"contentId": "PLother", "contentType": "LOCKUP_CONTENT_TYPE_PLAYLIST",
                                           "metadata": {"lockupMetadataViewModel": {"title": {"content": "People"}}}}}])
        videos = page([{"playlistVideoRenderer": {"videoId": "AAAAAAAAAAA", "title": {"runs": [{"text": "Known"}]}}},
                       {"playlistVideoRenderer": {"videoId": "BBBBBBBBBBB", "title": {"runs": [{"text": "New talk"}]}}}])
        web = Web({"https://www.youtube.com/@palantirtech/playlists": (200, lists),
                   "https://www.youtube.com/playlist?list=PLtalks": (200, videos)})
        write(self.repo, "palantir/index/sources.jsonl", common.dump_jsonl([
            {"url": "https://www.youtube.com/watch?v=AAAAAAAAAAA", "kind": "talk-video", "title": "Known",
             "date_published": None, "path": "palantir/talks/aipcon12/aipcon12-01-AAAAAAAAAAA.md"}]))
        before = tree(self.repo)
        code, out = self.run_all(["--source", "palantir-talks"], web)
        self.assertNotIn("https://www.youtube.com/playlist?list=PLother", web.calls)
        self.assertFalse(any("/feeds/" in u for u in web.calls))
        self.assertIn("palantir-talks diff: new 1", out)
        self.assertIn("  to transcribe by hand (AIPCon 12 | 2027): https://www.youtube.com/watch?v=BBBBBBBBBBB", out)
        self.assertEqual(tree(self.repo), before)


class TestYoutube(Base):
    # R16
    def test_the_dl_directory_is_read_and_youtube_build_runs_only_on_apply(self):
        dl = self.tmp / "dl"
        write(dl, "AAAAAAAAAAA.info.json", json.dumps({"id": "AAAAAAAAAAA", "channel": "Chan", "upload_date": "20261201",
                                                        "title": "Old"}))
        write(dl, "BBBBBBBBBBB.info.json", json.dumps({"id": "BBBBBBBBBBB", "channel": "Chan", "upload_date": "20261202",
                                                        "title": "New"}))
        write(dl, "BBBBBBBBBBB.en.vtt", "WEBVTT\n")
        write(self.repo, "youtube/chan/2026-12-01-AAAAAAAAAAA.md", "---\nvideo_id: AAAAAAAAAAA\n---\n")
        write(self.repo, "tools/youtube_build.py",
              "import pathlib, sys\npathlib.Path('youtube/chan/built.txt').write_text(' '.join(sys.argv[1:]))\n")
        write(self.repo, "SHA256SUMS", "")
        before = tree(self.repo)
        code, out = self.run_all(["--source", "youtube", "--dry-run", "--dl", str(dl), "--de16", "de16.txt"], Web({}))
        self.assertIn("youtube diff (dry run): new 1", out)
        self.assertIn(f"would run: python3 -I -B tools/youtube_build.py {dl} --de16 de16.txt", out)
        self.assertEqual(tree(self.repo), before)
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        code, out = self.run_all(["--source", "youtube", "--apply", "--dl", str(dl)], Web({}))
        self.assertEqual((self.repo / "youtube/chan/built.txt").read_text(), str(dl))
        self.assertIn("youtube/chan/built.txt", (self.repo / "SHA256SUMS").read_text())
        self.assertIn("youtube: new 1, changed 0, removed 0; not compared: 1; 1 files written", out)


class TestTools(unittest.TestCase):
    # R18
    def test_the_tools_import_only_the_standard_library_and_start_only_curl_and_python(self):
        allowed = set(sys.stdlib_module_names)
        for f in [ROOT / "tools" / "refresh_all.py"] + sorted(REFRESH.glob("*.py")):
            text = f.read_text(encoding="utf-8")
            for m in re.finditer(r"^\s*(?:import|from)\s+([A-Za-z_][\w]*)", text, re.M):
                self.assertIn(m.group(1), allowed, f"{f.name}: {m.group(0).strip()}")
            for m in re.finditer(r"subprocess\.run\(\s*(\[[^\]]*\]|[a-z_]+\(ctx\))", text):
                self.assertRegex(m.group(1), r'"curl"|sys\.executable|command\(ctx\)', f.name)
            self.assertNotRegex(text, r"(?i)cookie[s]?\s*=|--cookies|authorization:")


class TestRefreshPart6PalantirBlog(Base):
    def _post_url(self, slug="new-post"):
        return f"https://blog.palantir.com/{slug}-0123456789ab"

    def test_unreadable_sitemap_and_feed_abort_and_invalidate(self):
        write(self.repo, "palantir/index/sources.jsonl", "")
        u = self._post_url()
        good_sm = f"<urlset><url><loc>{u}</loc></url></urlset>"
        good_feed = "<rss><channel/></rss>"
        wb_sm = blog.WAYBACK.format(stamp=DATE[:4] + "1231", url=blog.SITEMAP)
        for label, pages, meta_name in (
            ("both_sitemaps_500", {blog.SITEMAP: (500, ""), wb_sm: (500, ""), blog.FEED: (200, good_feed)}, "sitemap-wayback.xml.meta.json"),
            ("truncated_sitemap", {blog.SITEMAP: (200, "<urlset><url><loc>" + u), wb_sm: (500, ""), blog.FEED: (200, good_feed)}, "sitemap-wayback.xml.meta.json"),
            ("feed_500", {blog.SITEMAP: (200, good_sm), blog.FEED: (500, "")}, "feed.xml.meta.json"),
            ("feed_malformed", {blog.SITEMAP: (200, good_sm), blog.FEED: (200, "<rss><channel>")}, "feed.xml.meta.json"),
        ):
            with self.subTest(case=label):
                self.cache = self.tmp / f"p6-{label}"
                with self.assertRaises(SystemExit):
                    self.run_all(["--source", "palantir-blog", "--dry-run"], Web(pages))
                meta_p = self.cache / "palantir-blog/discover" / meta_name
                self.assertFalse(meta_p.exists(), f"stale meta left for {label}")

    def test_fetch_one_marks_truncated_no_post_and_corrupt_feed_retryable(self):
        u = self._post_url()
        via = blog.WAYBACK.format(stamp=DATE[:4], url=u)
        for label, body, feed_body in (
            ("truncated_html", "<html><body><article>cut", "<rss><channel/></rss>"),
            ("no_post", "<html><body><p>not a post</p></body></html>", "<rss><channel/></rss>"),
            ("corrupt_feed", "<html><body><p>not a post</p></body></html>", "<rss><broken"),
        ):
            with self.subTest(case=label):
                self.cache = self.tmp / f"p6f-{label}"
                ctx, _ = self.ctx(blog, Web({via: (200, body), blog.FEED: (200, feed_body)}))
                rec = blog.fetch_one(ctx, {"url": u})
                self.assertEqual(rec["state"], "failed", (label, rec))
                self.assertTrue(rec.get("retryable"), (label, rec))
                if label == "corrupt_feed":
                    self.assertFalse((ctx.dir / "discover/feed.xml.meta.json").exists())

    def test_adversary_p6_fixes(self):
        write(self.repo, "palantir/index/sources.jsonl", "")
        u = self._post_url()
        good_sm = f"<urlset><url><loc>{u}</loc></url></urlset>"
        good_feed = "<rss><channel/></rss>"
        wb_sm = blog.WAYBACK.format(stamp=DATE[:4] + "1231", url=blog.SITEMAP)
        # 1. Empty or non-POST sitemap falls back to Wayback (incomplete) or aborts if Wayback also empty.
        self.cache = self.tmp / "p6-empty-sm"
        self.run_all(["--source", "palantir-blog", "--dry-run"],
                     Web({blog.SITEMAP: (200, "<urlset></urlset>"), wb_sm: (200, good_sm), blog.FEED: (200, good_feed)}))
        self.assertFalse(json.loads((self.cache / "palantir-blog/listing.json").read_text())["complete"])
        self.cache = self.tmp / "p6-empty-both"
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "palantir-blog", "--dry-run"],
                         Web({blog.SITEMAP: (200, "<urlset></urlset>"), wb_sm: (200, "<urlset><url><loc>https://blog.palantir.com/about</loc></url></urlset>"), blog.FEED: (200, good_feed)}))
        # 2. Truncated live sitemap (has <urlset in first 2000 bytes) falls back to Wayback instead of aborting.
        self.cache = self.tmp / "p6-trunc-fb"
        self.run_all(["--source", "palantir-blog", "--dry-run"],
                     Web({blog.SITEMAP: (200, "<urlset><url><loc>" + u), wb_sm: (200, good_sm), blog.FEED: (200, good_feed)}))
        self.assertFalse(json.loads((self.cache / "palantir-blog/listing.json").read_text())["complete"])
        # 3. Well-formed non-RSS XML feed is rejected and invalidated.
        self.cache = self.tmp / "p6-html-feed"
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "palantir-blog", "--dry-run"],
                         Web({blog.SITEMAP: (200, good_sm), blog.FEED: (200, "<html><body>challenge</body></html>")}))
        self.assertFalse((self.cache / "palantir-blog/discover/feed.xml.meta.json").exists())
        # 4. Wayback 503 marks retryable=True and failing feed is fetched only once per run.
        self.cache = self.tmp / "p6-retry-once"
        web = Web({blog.WAYBACK.format(stamp=DATE[:4], url=u): (503, ""),
                   blog.WAYBACK.format(stamp=DATE[:4], url=self._post_url("second")): (503, ""),
                   blog.FEED: (500, "")})
        ctx, _ = self.ctx(blog, web)
        r1 = blog.fetch_one(ctx, {"url": u})
        r2 = blog.fetch_one(ctx, {"url": self._post_url("second")})
        self.assertTrue(r1.get("retryable") and r2.get("retryable"))
        self.assertEqual(web.calls.count(blog.FEED), 1, web.calls)

    def test_truncated_snapshot_retries_and_recovers_in_same_cache(self):
        write(self.repo, "palantir/index/sources.jsonl", "")
        u = self._post_url()
        via = blog.WAYBACK.format(stamp=DATE[:4], url=u)
        sm = f"<urlset><url><loc>{u}</loc></url></urlset>"
        good_feed = "<rss><channel/></rss>"
        good_html = (
            '<html><head><script type="application/ld+json">{"datePublished": "2026-12-01T10:00:00Z"}</script></head>'
            '<body><article><h1 data-testid="storyTitle" id="a1">Recovered Post</h1>'
            '<p id="b2">Recovered body.</p></article></body></html>'
        )
        # 1. End-to-end two-run recovery via refresh_all on the same cache.
        self.cache = self.tmp / "p6-trunc-recover-all"
        web1 = Web({blog.SITEMAP: (200, sm), blog.FEED: (200, good_feed), via: (200, "<html><body><article>cut")})
        code1, out1 = self.run_all(["--source", "palantir-blog"], web1)
        self.assertNotEqual(code1, 0, out1)
        plan1 = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-blog/plan.jsonl")}
        self.assertEqual(plan1[u]["state"], "failed", plan1)
        self.assertTrue(plan1[u].get("retryable"), plan1)
        wb_meta = self.cache / "palantir-blog/raw/wayback" / (blog.file_name(u) + ".html.meta.json")
        self.assertFalse(wb_meta.exists(), "truncated wayback cache meta must be invalidated")

        web2 = Web({blog.SITEMAP: (200, sm), blog.FEED: (200, good_feed), via: (200, good_html)})
        code2, out2 = self.run_all(["--source", "palantir-blog"], web2)
        self.assertEqual(code2, 0, out2)
        self.assertIn(via, web2.calls)
        fetched2 = {r["url"]: r for r in common.read_jsonl(self.cache / "palantir-blog/fetched.jsonl")}
        self.assertEqual((fetched2[u]["state"], fetched2[u]["route"]), ("ok", "wayback"), fetched2)
        conv2 = {r["url"]: r for r in common.read_jsonl(self.cache / "palantir-blog/converted.jsonl")}
        self.assertEqual(conv2[u]["state"], "ok", conv2)
        plan2 = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-blog/plan.jsonl")}
        self.assertEqual(plan2[u]["state"], "new", plan2)

        # 2. Direct fetch_one twice on the same cache also invalidates and recovers.
        self.cache = self.tmp / "p6-trunc-recover-direct"
        ctx1, _ = self.ctx(blog, Web({via: (200, "<html><body><article>cut"), blog.FEED: (200, good_feed)}))
        r1 = blog.fetch_one(ctx1, {"url": u})
        self.assertEqual(r1["state"], "failed", r1)
        self.assertTrue(r1.get("retryable"), r1)
        self.assertFalse((ctx1.dir / "raw/wayback" / (blog.file_name(u) + ".html.meta.json")).exists())
        web_d2 = Web({via: (200, good_html), blog.FEED: (200, good_feed)})
        ctx2, _ = self.ctx(blog, web_d2)
        r2 = blog.fetch_one(ctx2, {"url": u})
        self.assertEqual((r2["state"], r2["route"]), ("ok", "wayback"), r2)
        self.assertIn(via, web_d2.calls)


class TestRefreshPart5Youtube(Base):
    def test_partial_build_failure_updates_sums_and_exits_nonzero(self):
        dl = self.tmp / "dl"
        write(dl, "newVid00001.info.json", json.dumps({"id": "newVid00001", "title": "V", "upload_date": "20261201"}))
        write(self.repo, "tools/youtube_build.py",
              "import pathlib, sys\n"
              "p = pathlib.Path('youtube/chan/partial.md')\n"
              "p.parent.mkdir(parents=True, exist_ok=True)\n"
              "p.write_text('partial', encoding='utf-8')\n"
              "sys.exit(1)\n")
        write(self.repo, "SHA256SUMS", "")
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        code, out = self.run_all(["--source", "youtube", "--apply", "--dl", str(dl)], Web({}))
        self.assertEqual(code, 1, out)
        self.assertIn("exit 1", out)
        sums = (self.repo / "SHA256SUMS").read_text(encoding="utf-8")
        self.assertIn("youtube/chan/partial.md", sums)


class TestRefreshPart4RefreshAll(Base):
    NEWS = TestAnthropic.NEWS

    def test_delta_first_defaults_and_recheck_flag(self):
        docs_repo(self.repo)
        code, out = self.run_all(["--source", "palantir-docs", "--dry-run"], Web(docs_site()))
        self.assertEqual(code, 0, out)
        self.assertIn("palantir-docs diff (dry run): new 1, removed 1", out)
        self.assertIn("palantir-docs fetch (dry run): to fetch 1", out)
        self.assertIn("not compared: 2", out)
        self.cache = self.tmp / "recheck"
        code2, out2 = self.run_all(["--source", "palantir-docs", "--dry-run", "--recheck"], Web(docs_site()))
        self.assertEqual(code2, 0, out2)
        self.assertIn("palantir-docs diff (dry run): new 1, recheck 2, removed 1", out2)
        self.assertIn("palantir-docs fetch (dry run): to fetch 3", out2)
        self.assertFalse(anthropic.wants_recheck(None, {"date": None}, {"copied": "2026-12-01"}))

    def test_url_flag_validation_and_single_url_scope(self):
        docs_repo(self.repo)
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.cache), "--url", DOCS + "/foundry/ontology/links/"], repo=self.repo)
            self.assertEqual(e.exception.code, 2)
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.cache), "--source", "youtube", "--url", "https://www.youtube.com/watch?v=abc"], repo=self.repo)
            self.assertEqual(e.exception.code, 2)
        target = DOCS + "/foundry/ontology/links/"
        code, out = self.run_all(["--source", "palantir-docs", "--url", target, "--dry-run"], Web(docs_site()))
        self.assertEqual(code, 0, out)
        plan = common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")
        self.assertEqual([e["url"] for e in plan], [target])
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "palantir-docs", "--url", "https://example.com/nope", "--dry-run"], Web(docs_site()))
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "anthropic", "--url", "https://claude.com/pricing", "--dry-run"], Web({}))
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "palantir-blog", "--url", "https://blog.palantir.com/tagged/ai", "--dry-run"], Web({}))

    def test_two_phase_discover_prevents_partial_apply_and_reports_failures(self):
        TestAnthropic.fixture(self)
        before = tree(self.repo)
        # Source 1 (anthropic) discovers a valid new page; source 2 (palantir-docs) fails discover (404 landing).
        with self.assertRaises(SystemExit) as cm:
            self.run_all(["--source", "anthropic", "--source", "palantir-docs", "--apply"],
                         Web(TestAnthropic.site(self)))
        self.assertIsInstance(cm.exception.code, str)
        self.assertIn("palantir-docs discover:", cm.exception.code)
        self.assertEqual(tree(self.repo), before)
        self.assertFalse((self.repo / "anthropic/writing/news/widget-eight.md").exists())

        # Failing youtube_build.py returns exit 1 from refresh_all.
        dl = self.tmp / "dl"
        write(dl, "newVid00001.info.json", json.dumps({"id": "newVid00001", "title": "V", "upload_date": "20261201"}))
        write(self.repo, "tools/youtube_build.py", "import sys; sys.exit(1)\n")
        write(self.repo, "SHA256SUMS", "")
        self.cache = self.tmp / "yt-fail"
        code, out = self.run_all(["--source", "youtube", "--apply", "--dl", str(dl)], Web({}))
        self.assertEqual(code, 1, out)

    def test_failed_render_exits_1_and_retries_on_repeat_apply(self):
        TestAnthropic.fixture(self)
        checker = self.repo / "ci" / "check_anthropic.py"
        orig_checker = checker.read_bytes()
        checker.write_text('import sys; print("broken render"); sys.exit(1)\n', encoding="utf-8")
        # Run 1: files written, render fails -> exit 1 and pending marker recorded.
        code1, out1 = self.run_all(["--source", "anthropic", "--apply"], Web(TestAnthropic.site(self)))
        self.assertEqual(code1, 1, out1)
        self.assertIn("render anthropic: exit 1: broken render", out1)
        pending = self.cache / "render_pending.json"
        self.assertTrue(pending.is_file(), out1)
        # Run 2: nothing new to write, render still broken -> STILL runs render and exits 1.
        code2, out2 = self.run_all(["--source", "anthropic", "--apply"], Web(TestAnthropic.site(self)))
        self.assertEqual(code2, 1, out2)
        self.assertIn("render anthropic: exit 1: broken render", out2)
        self.assertTrue(pending.is_file(), out2)
        # Run 3: real checker restored, nothing new to write -> retries render, exits 0, clears marker.
        checker.write_bytes(orig_checker)
        code3, out3 = self.run_all(["--source", "anthropic", "--apply"], Web(TestAnthropic.site(self)))
        self.assertEqual(code3, 0, out3)
        self.assertIn("render anthropic: exit 0", out3)
        self.assertFalse(pending.exists())
        # Run 4: clean repeat with nothing written and no pending render -> skips render, exits 0.
        code4, out4 = self.run_all(["--source", "anthropic", "--apply"], Web(TestAnthropic.site(self)))
        self.assertEqual(code4, 0, out4)
        self.assertIn("check: not run (nothing applied)", out4)

    def test_apply_skips_nested_check_and_caller_runs_plain_checker(self):
        TestAnthropic.fixture(self)
        marker = self.tmp / "check-ran"
        write(self.repo, "check", f"#!/bin/sh\ntouch {marker}\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        code, out = self.run_all(["--source", "anthropic", "--apply"], Web(TestAnthropic.site(self)))
        self.assertEqual(code, 0, out)
        self.assertFalse(marker.exists(), "./check must not be invoked by refresh_all.py")
        self.assertTrue(out.rstrip().endswith("check: not run (run ap check or GitHub rust)"), out[-400:])
        done = subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_adversary_p4_fixes(self):
        # 1. --url refuses multi-source, --step, and --no-recheck (exit 2).
        docs_repo(self.repo)
        with contextlib.redirect_stderr(io.StringIO()):
            for bad in (
                ["--source", "palantir-docs", "--source", "anthropic", "--url", DOCS + "/foundry/ontology/links/"],
                ["--source", "palantir-docs", "--url", DOCS + "/foundry/ontology/links/", "--step", "diff"],
                ["--source", "palantir-docs", "--url", DOCS + "/foundry/ontology/links/", "--no-recheck"],
            ):
                with self.assertRaises(SystemExit) as e:
                    refresh_all.main(["--cache", str(self.cache)] + bad, repo=self.repo)
                self.assertEqual(e.exception.code, 2, bad)
        # 2. anthropic --url rejects query strings and lowercases scheme/host.
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "anthropic", "--url", "https://www.anthropic.com/news/foo?utm=1", "--dry-run"], Web({}))
        self.cache = self.tmp / "anth-upper"
        code, _ = self.run_all(["--source", "anthropic", "--url", "HTTPS://WWW.ANTHROPIC.COM/news/foo#top", "--dry-run"], Web({}))
        self.assertEqual(code, 0)
        disc = common.read_jsonl(self.cache / "anthropic/discovered.jsonl")
        self.assertEqual([d["url"] for d in disc], ["https://www.anthropic.com/news/foo"])
        # 3. --recheck on youtube does not emit bogus recheck state.
        dl = self.tmp / "dl-yt"
        write(dl, "oldVid00001.info.json", json.dumps({"id": "oldVid00001", "title": "Old", "upload_date": "20261201"}))
        write(self.repo, "youtube/chan/2026-12-01-oldVid00001.md", "---\nvideo_id: oldVid00001\n---\n")
        self.cache = self.tmp / "yt-rc"
        code, out = self.run_all(["--source", "youtube", "--dl", str(dl), "--recheck", "--dry-run"], Web({}))
        self.assertEqual(code, 0, out)
        self.assertNotIn("recheck 1", out)
        # 4. corrupt stats.json (non-dict / null value) does not crash summary.
        self.cache = self.tmp / "bad-stats"
        (self.cache / "palantir-docs").mkdir(parents=True, exist_ok=True)
        for bad in ("[]", '{"not_compared": null}'):
            (self.cache / "palantir-docs/stats.json").write_text(bad, encoding="utf-8")
            ctx = type("C", (), {"dir": self.cache / "palantir-docs", "not_compared": 0})()
            self.assertEqual(refresh_all.not_compared_of(ctx), 0)
            self.assertEqual(refresh_all.not_compared_of(ctx, use_stats=False), 0)

    def test_url_run_writes_incomplete_listing_so_followup_step_diff_never_marks_removed(self):
        docs_repo(self.repo)
        code, out = self.run_all(["--source", "palantir-docs", "--url", DOCS + "/foundry/ontology/overview/", "--dry-run"], Web(docs_site()))
        self.assertEqual(code, 0, out)
        listing = json.loads((self.cache / "palantir-docs/listing.json").read_text(encoding="utf-8"))
        self.assertIs(listing["complete"], False, listing)
        code2, out2 = self.run_all(["--source", "palantir-docs", "--step", "diff"], Web(docs_site()))
        self.assertEqual(code2, 0, out2)
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan[DOCS + "/foundry/ontology/objects/"], "unlisted", plan)
        self.assertEqual(plan[DOCS + "/foundry/ontology/gone/"], "unlisted", plan)
        self.assertNotIn("removed", plan.values(), plan)

    def test_targeted_blog_url_falls_back_to_rss_on_fresh_cache(self):
        tb = TestPalantirBlog()
        tb.repo = self.repo
        tb.repo_with_old_post()
        pages = tb.site(wayback=False)
        code, out = self.run_all(["--source", "palantir-blog", "--url", tb.POST], Web(pages))
        self.assertEqual(code, 0, out)
        plan = common.read_jsonl(self.cache / "palantir-blog/plan.jsonl")
        self.assertEqual([e["url"] for e in plan], [tb.POST], plan)
        self.assertEqual(plan[0]["state"], "new", plan)
        rec = {r["url"]: r for r in common.read_jsonl(self.cache / "palantir-blog/fetched.jsonl")}[tb.POST]
        self.assertEqual((rec["route"], rec["state"]), ("rss", "ok"), rec)
        conv = {r["url"]: r for r in common.read_jsonl(self.cache / "palantir-blog/converted.jsonl")}[tb.POST]
        self.assertEqual(conv["state"], "ok", conv)

    def test_repeated_source_is_deduplicated_before_two_phase_apply(self):
        TestAnthropic.fixture(self)
        code, out = self.run_all(
            ["--source", "anthropic", "--source", "anthropic", "--apply"],
            Web(TestAnthropic.site(self)),
        )
        self.assertEqual(code, 0, out)
        self.assertIn("render anthropic: exit 0", out)
        man = [r for r in common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
               if "widget-eight" in r.get("path", "")]
        self.assertEqual(len(man), 1, man)
        self.assertEqual(man[0]["path"], "anthropic/writing/news/widget-eight.md")
        self.assertFalse((self.repo / "anthropic/writing/news/widget-eight-2.md").exists())


class TestRefreshPart3PalantirDocs(Base):
    def _rw(self, pages):
        class RW(Web):
            def __call__(self, url):
                self.calls.append(url)
                v = self.pages.get(url)
                if v is None:
                    return 404, url, "text/html", b"nf"
                body = v[1] if isinstance(v[1], bytes) else v[1].encode()
                return v[0], (v[2] if len(v) > 2 else url), "text/html", body
        return RW(pages)

    def _p(self, md, title, slug, side=(), bar=("/foundry/ontology/overview/",)):
        return next_page(dict(
            navBarProps={"items": [link(u, u) for u in bar]},
            sidebarNavProps={"items": [link(u, u) for u in side]},
            markdown=md,
            metadata={"data": {"pageTitle": title, "slug": slug}},
        ))

    def _seed_api(self, count=10, removed_first=0):
        (self.repo / "ci").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        pg = common.read_jsonl(self.repo / "palantir/index/pages.jsonl")
        man = common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")
        for i in range(count):
            rel = f"palantir/docs/foundry/api/p{i}.md"
            data = (docs.pages().front_matter(f"p{i}", f"/foundry/api/p{i}/", "2026-11-01") + f"# p{i}\n").encode()
            write(self.repo, rel, data)
            u = f"{DOCS}/foundry/api/p{i}/"
            pg.append({"url": u, "section": "foundry/api", "title": f"p{i}", "path": rel})
            row = {"path": rel, "sha256": sha(data), "class": "documentation", "source": u,
                   "copied": "2026-11-01", "title": f"p{i}", "former": []}
            if i < removed_first:
                row["publisher_state"] = "removed"
            man.append(row)
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", sorted(pg, key=lambda r: r["url"]))
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(man, key=lambda r: r["path"]))

    def test_dead_fallback_section_marks_unlisted_not_removed(self):
        docs_repo(self.repo)
        self._seed_api(count=6)
        w = dict(docs_site())  # foundry/api pages all return 404
        self.run_all(["--source", "palantir-docs"], self._rw(w))
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        for i in range(6):
            self.assertEqual(plan[f"{DOCS}/foundry/api/p{i}/"], "unlisted", plan)

    def test_removed_rows_stay_removed_after_apply_and_self_only_sidebar(self):
        docs_repo(self.repo)
        self._seed_api(count=4, removed_first=2)
        w = dict(docs_site())
        # Correct link(url, text) order! p2 serves a self-only sidebar listing only p2 (not p3).
        w[f"{DOCS}/foundry/api/p2/"] = (200, self._p("# p2\n", "p2", "/foundry/api/p2/", side=["/foundry/api/p2/"]))
        self.run_all(["--source", "palantir-docs", "--apply"], self._rw(w))
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan[f"{DOCS}/foundry/api/p3/"], "unlisted", plan)
        man = {r["path"]: r for r in common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")}
        self.assertEqual(man["palantir/docs/foundry/api/p0.md"].get("publisher_state"), "removed")
        self.assertEqual(man["palantir/docs/foundry/api/p1.md"].get("publisher_state"), "removed")

    def test_partial_sidebar_listing_2_of_10_keeps_rest_unlisted(self):
        docs_repo(self.repo)
        self._seed_api(count=10)
        w = dict(docs_site())
        # p0 answers with a sidebar listing only 2 of the 10 known pages (p0, p1); p2..p9 unreached!
        w[f"{DOCS}/foundry/api/p0/"] = (200, self._p("# p0\n", "p0", "/foundry/api/p0/", side=["/foundry/api/p0/", "/foundry/api/p1/"]))
        self.run_all(["--source", "palantir-docs"], self._rw(w))
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        for i in range(2, 10):
            self.assertEqual(plan[f"{DOCS}/foundry/api/p{i}/"], "unlisted", (i, plan))

    def test_copied_and_new_redirects_and_slug_collision_fail_with_owner(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        ov_url = f"{DOCS}/foundry/ontology/overview/"
        ov_path = self.repo / "palantir/docs/foundry/ontology/overview.md"
        ov_before = ov_path.read_bytes()
        obj_url = f"{DOCS}/foundry/ontology/objects/"
        obj_path = self.repo / "palantir/docs/foundry/ontology/objects.md"
        obj_before = obj_path.read_bytes()
        alias_slug = f"{DOCS}/foundry/ontology/alias-slug/"
        a_url = f"{DOCS}/foundry/ontology/links-a/"
        b_url = f"{DOCS}/foundry/ontology/links-b/"
        old_links = f"{DOCS}/foundry/ontology/links-old/"
        side = ["/foundry/ontology/overview/", "/foundry/ontology/objects/", "/foundry/ontology/links/",
                "/foundry/ontology/links-old/", "/foundry/ontology/alias-slug/",
                "/foundry/ontology/links-a/", "/foundry/ontology/links-b/"]
        w = dict(docs_site())
        w[f"{DOCS}/foundry/"] = (200, self._p("# F\n", "F", "/foundry/", side=side))
        w[ov_url] = (200, self._p("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview", "/foundry/ontology/overview/", side=side))
        # Copied page objects/ redirects to overview/
        w[obj_url] = (200, w[ov_url][1], ov_url)
        # New URL redirects to links/
        w[old_links] = (200, w[f"{DOCS}/foundry/ontology/links/"][1], f"{DOCS}/foundry/ontology/links/")
        # Non-redirecting slug collision with copied overview.md
        w[alias_slug] = (200, self._p("# Wrong\n", "Wrong", "/foundry/ontology/overview/"))
        # Two non-redirecting new URLs sharing slug /foundry/ontology/links-shared/
        w[a_url] = (200, self._p("# Body A\n", "A", "/foundry/ontology/links-shared/"))
        w[b_url] = (200, self._p("# Body B\n", "B", "/foundry/ontology/links-shared/"))

        import unittest.mock as mock
        with mock.patch.object(refresh_all, "finish", return_value=(True, "not run (run ap check or GitHub rust)")) as fin:
            code, out = self.run_all(["--source", "palantir-docs", "--recheck", "--apply"], self._rw(w))
        self.assertEqual(fin.call_count, 1)
        self.assertEqual(code, 1, out)
        self.assertIn("check: not run (run ap check or GitHub rust)", out)
        self.assertIn(f"path taken by {ov_url}", out)
        self.assertIn(f"path taken by {a_url}", out)
        self.assertIn(f"redirected to {ov_url}", out)
        self.assertIn(f"redirected to {DOCS}/foundry/ontology/links/", out)
        self.assertEqual(ov_path.read_bytes(), ov_before)
        self.assertEqual(obj_path.read_bytes(), obj_before)
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        self.assertEqual(conv[obj_url]["state"], "failed")
        self.assertIn("redirected to", conv[obj_url]["reason"])
        self.assertEqual(conv[old_links]["state"], "failed")
        self.assertIn("redirected to", conv[old_links]["reason"])
        self.assertEqual(conv[alias_slug]["state"], "failed")
        self.assertEqual(conv[alias_slug]["reason"], f"path taken by {ov_url}")
        self.assertEqual(conv[b_url]["state"], "failed")
        self.assertEqual(conv[b_url]["reason"], f"path taken by {a_url}")
        shared_file = self.repo / "palantir/docs/foundry/ontology/links-shared.md"
        self.assertIn("# Body A", shared_file.read_text(encoding="utf-8"))
        self.assertNotIn("# Body B", shared_file.read_text(encoding="utf-8"))
        paths = [r["path"] for r in common.read_jsonl(self.repo / "palantir/index/pages.jsonl") if r.get("path")]
        self.assertEqual(len(paths), len(set(paths)), paths)

    def test_adversary_p3_fixes(self):
        # 1. Fallback sidebar listing 9 of 10 known pages (1 genuinely removed) marks p9 as removed, not unlisted.
        docs_repo(self.repo)
        self._seed_api(count=10)
        w = dict(docs_site())
        w[f"{DOCS}/foundry/api/p0/"] = (200, self._p("# p0\n", "p0", "/foundry/api/p0/",
                                                    side=[f"/foundry/api/p{i}/" for i in range(9)]))
        self.run_all(["--source", "palantir-docs"], self._rw(w))
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan[f"{DOCS}/foundry/api/p9/"], "removed", plan)

        # 2. listing.json validation rejects corrupt JSON, missing/non-bool complete, falsy non-list incomplete_sections.
        ctx, _ = self.ctx(docs, Web({}))
        for bad in ("{not-json", "{}", '{"complete": "false"}', '{"complete": true, "incomplete_sections": false}'):
            (ctx.dir / "listing.json").write_text(bad, encoding="utf-8")
            with self.assertRaises(SystemExit):
                common.diff(ctx)

        # 3. norm() rejects '..' and section_of() returns '' for URLs outside BASE.
        self.assertIsNone(docs.norm(f"{DOCS}/foundry/../other/"))
        self.assertEqual(docs.section_of("https://example.com/other/path/here"), "")

        # 4. Slug collision against a manifest-only row (absent from pages.jsonl) fails with owner.
        self.cache = self.tmp / "man-only"
        docs_repo(self.repo)
        (self.repo / "ci").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        taken_rel = "palantir/docs/foundry/ontology/man-only.md"
        taken_src = f"{DOCS}/foundry/ontology/original-owner/"
        write(self.repo, taken_rel, b"# Orig\n")
        mrows = common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")
        mrows.append({"path": taken_rel, "sha256": sha(b"# Orig\n"), "class": "documentation",
                      "source": taken_src, "copied": "2026-11-01", "title": "Orig", "former": []})
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(mrows, key=lambda r: r["path"]))
        col_url = f"{DOCS}/foundry/ontology/collider/"
        w2 = dict(docs_site())
        w2[f"{DOCS}/foundry/"] = (200, self._p("# F\n", "F", "/foundry/", side=["/foundry/ontology/overview/", "/foundry/ontology/collider/"]))
        w2[col_url] = (200, self._p("# Bad\n", "Bad", "/foundry/ontology/man-only/"))
        code_col, out_col = self.run_all(["--source", "palantir-docs"], self._rw(w2))
        self.assertEqual(code_col, 1, out_col)
        self.assertIn(f"path taken by {taken_src}", out_col)
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        self.assertEqual(conv[col_url]["state"], "failed")
        self.assertEqual(conv[col_url]["reason"], f"path taken by {taken_src}")

        # 5. Empty 200 invalidates HTTP cache online and sets empty body reason.
        self.cache = self.tmp / "empty-200"
        empty_url = f"{DOCS}/foundry/ontology/empty/"
        ctx2, _ = self.ctx(docs, self._rw({empty_url: (200, b"")}))
        rec = docs.fetch_one(ctx2, {"url": empty_url})
        self.assertEqual(rec["state"], "failed")
        self.assertTrue(rec.get("retryable"))
        self.assertIn("empty body", rec["reason"])
        dest = pathlib.Path(rec["file"])
        self.assertFalse(dest.with_name(dest.name + ".meta.json").exists())

        # 6. Redirecting category page aborts discover() online.
        self.cache = self.tmp / "cat-redir"
        w3 = dict(docs_site())
        w3[f"{DOCS}/foundry/ontology/overview/"] = (200, w3[f"{DOCS}/foundry/"][1], f"{DOCS}/foundry/")
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "palantir-docs"], self._rw(w3))

    def test_two_page_section_with_empty_sidebar_marks_unlisted_not_removed(self):
        docs_repo(self.repo)
        pg = common.read_jsonl(self.repo / "palantir/index/pages.jsonl")
        man = common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")
        for slug in ("overview", "detail"):
            rel = f"palantir/docs/foundry/alpha/{slug}.md"
            data = (docs.pages().front_matter(slug, f"/foundry/alpha/{slug}/", "2026-11-01") + f"# {slug}\n").encode()
            write(self.repo, rel, data)
            u = f"{DOCS}/foundry/alpha/{slug}/"
            pg.append({"url": u, "section": "foundry/alpha", "title": slug, "path": rel})
            man.append({"path": rel, "sha256": sha(data), "class": "documentation", "source": u,
                        "copied": "2026-11-01", "title": slug, "former": []})
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", sorted(pg, key=lambda r: r["url"]))
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(man, key=lambda r: r["path"]))
        w = dict(docs_site())
        w[f"{DOCS}/foundry/"] = (200, self._p(
            "# Foundry\n", "Foundry", "/foundry/",
            bar=("/foundry/ontology/overview/", "/foundry/alpha/overview/"),
            side=("/foundry/ontology/overview/", "/foundry/ontology/objects/", "/foundry/ontology/links/"),
        ))
        w[f"{DOCS}/foundry/alpha/overview/"] = (200, self._p("# Overview\n", "Overview", "/foundry/alpha/overview/", side=[]))
        w[f"{DOCS}/foundry/alpha/detail/"] = (200, self._p("# Detail\n", "Detail", "/foundry/alpha/detail/", side=[]))
        self.run_all(["--source", "palantir-docs"], self._rw(w))
        listing = json.loads((self.cache / "palantir-docs/listing.json").read_text(encoding="utf-8"))
        self.assertIn("foundry/alpha", listing["incomplete_sections"], listing)
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan[f"{DOCS}/foundry/alpha/overview/"], "unlisted", plan)
        self.assertEqual(plan[f"{DOCS}/foundry/alpha/detail/"], "unlisted", plan)

    def test_apply_plan_stale_cache_collision_exits_1_and_keeps_valid_pages(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        good_url = f"{DOCS}/foundry/ontology/good/"
        stale_url = f"{DOCS}/foundry/ontology/stale/"
        on_disk_url = f"{DOCS}/foundry/ontology/on-disk/"
        orig_url = f"{DOCS}/foundry/ontology/original-owner/"
        side = ["/foundry/ontology/overview/", "/foundry/ontology/objects/", "/foundry/ontology/links/",
                "/foundry/ontology/good/", "/foundry/ontology/stale/", "/foundry/ontology/on-disk/"]
        w = dict(docs_site())
        w[f"{DOCS}/foundry/"] = (200, self._p("# F\n", "F", "/foundry/", side=side))
        w[f"{DOCS}/foundry/ontology/overview/"] = (
            200, self._p("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview",
                         "/foundry/ontology/overview/", side=side))
        w[good_url] = (200, self._p("# Good\n", "Good", "/foundry/ontology/good/"))
        w[stale_url] = (200, self._p("# Stale\n", "Stale", "/foundry/ontology/stale/"))
        w[on_disk_url] = (200, self._p("# OnDisk\n", "OnDisk", "/foundry/ontology/on-disk/"))
        code1, out1 = self.run_all(["--source", "palantir-docs"], self._rw(w))
        self.assertEqual(code1, 0, out1)
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        for u in (good_url, stale_url, on_disk_url):
            self.assertEqual(conv[u]["state"], "ok", conv)

        # Mutate repo between convert and --step apply
        stale_rel = "palantir/docs/foundry/ontology/stale.md"
        on_disk_rel = "palantir/docs/foundry/ontology/on-disk.md"
        write(self.repo, stale_rel, b"# Original owner\n")
        write(self.repo, on_disk_rel, b"# Untracked\n")
        pg = common.read_jsonl(self.repo / "palantir/index/pages.jsonl")
        pg.append({"url": orig_url, "section": "foundry/ontology", "title": "Orig", "path": stale_rel})
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", sorted(pg, key=lambda r: r["url"]))
        man = common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")
        man.append({"path": stale_rel, "sha256": sha(b"# Original owner\n"), "class": "documentation",
                    "source": orig_url, "copied": "2026-11-01", "title": "Orig", "former": []})
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(man, key=lambda r: r["path"]))

        import unittest.mock as mock
        with mock.patch.object(refresh_all, "finish", return_value=(True, "not run (run ap check or GitHub rust)")) as fin:
            code2, out2 = self.run_all(["--source", "palantir-docs", "--step", "apply", "--apply"], self._rw(w))
        self.assertEqual(fin.call_count, 1)
        self.assertEqual(code2, 1, out2)
        self.assertIn("check: not run (run ap check or GitHub rust)", out2)
        self.assertIn(stale_url, out2)
        self.assertIn(orig_url, out2)
        self.assertIn(on_disk_url, out2)
        self.assertEqual((self.repo / stale_rel).read_bytes(), b"# Original owner\n")
        self.assertEqual((self.repo / on_disk_rel).read_bytes(), b"# Untracked\n")
        pages_after = {r["url"]: r for r in common.read_jsonl(self.repo / "palantir/index/pages.jsonl")}
        self.assertIn(good_url, pages_after)
        self.assertNotIn(stale_url, pages_after)
        self.assertNotIn(on_disk_url, pages_after)
        man_after = {r["path"]: r for r in common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")}
        good_rel = "palantir/docs/foundry/ontology/good.md"
        self.assertIn(good_rel, man_after)
        log = {r["url"]: r for r in common.read_jsonl(self.repo / f"palantir/raw/fetch-logs/refresh-{DATE}-palantir-docs.jsonl")}
        self.assertIn(good_url, log)
        self.assertNotIn(stale_url, log)
        self.assertNotIn(on_disk_url, log)
        self.assertIn(f"  {good_rel}\n", (self.repo / "SHA256SUMS").read_text(encoding="utf-8"))

    def test_discover_aborts_on_bad_landing_missing_next_data_and_empty_nav(self):
        docs_repo(self.repo)
        empty_nav = self._p("# Empty\n", "Empty", "/foundry/", side=(), bar=())
        cases = (
            ("landing_404", {f"{DOCS}/apollo/": (404, b"")}, "discover/apollo.html.meta.json"),
            ("category_404", {f"{DOCS}/foundry/ontology/overview/": (404, b"")}, "discover/foundry/ontology/overview.html.meta.json"),
            ("missing_next_data", {f"{DOCS}/foundry/": (200, b"<html>no next data</html>")}, "discover/foundry.html.meta.json"),
            ("empty_nav", {f"{DOCS}/foundry/": (200, empty_nav), f"{DOCS}/apollo/": (200, empty_nav),
                           f"{DOCS}/gotham/": (200, empty_nav)}, None),
        )
        for label, overrides, meta_rel in cases:
            with self.subTest(case=label):
                self.cache = self.tmp / f"disc-{label}"
                w = dict(docs_site())
                w.update(overrides)
                with self.assertRaises(SystemExit):
                    self.run_all(["--source", "palantir-docs", "--dry-run"], self._rw(w))
                if meta_rel:
                    self.assertFalse((self.cache / "palantir-docs" / meta_rel).exists(), meta_rel)


class TestRefreshPart2Anthropic(Base):
    def _rw(self, pages):
        class RW(Web):
            def __call__(self, url):
                self.calls.append(url)
                v = self.pages.get(url)
                if v is None:
                    return 404, url, "text/html", b"nf"
                body = v[1] if isinstance(v[1], bytes) else v[1].encode()
                return v[0], (v[2] if len(v) > 2 else url), "text/html", body
        return RW(pages)

    def test_empty_invalid_sitemapindex_and_out_of_scope_sitemaps_abort_and_invalidate(self):
        TestAnthropic.fixture(self)
        for label, bad in (
            ("empty", "<urlset></urlset>"),
            ("out_of_scope", "<urlset><url><loc>https://claude.com/pricing</loc></url></urlset>"),
            ("truncated", "<urlset><url><loc>https://claude.com/customers/a</loc>"),
            ("sitemapindex", "<sitemapindex><sitemap><loc>https://claude.com/s1.xml</loc></sitemap></sitemapindex>"),
        ):
            with self.subTest(case=label):
                self.cache = self.tmp / f"sm-{label}"
                pages = {
                    anthropic.SITEMAPS[0]: (200, "<urlset><url><loc>https://www.anthropic.com/news/stub</loc></url></urlset>"),
                    anthropic.SITEMAPS[1]: (200, bad),
                    anthropic.SITEMAPS[2]: (200, "<urlset><url><loc>https://claude.dev/blog/stub/</loc></url></urlset>"),
                }
                with self.assertRaises(SystemExit):
                    self.run_all(["--source", "anthropic", "--dry-run"], self._rw(pages))
                sm1_meta = self.cache / "anthropic/discover/claude.com-sitemap.xml.meta.json"
                self.assertFalse(sm1_meta.exists(), f"stale sitemap meta left for {label}")

    def test_empty_and_js_shell_pages_refused_as_failed_retryable(self):
        h = anthropic.html()
        cases = (
            ("https://claude.com/customers/acme", b'<html><body><div id="root"></div></body></html>'),
            ("https://claude.dev/blog/x/", b'<html><body><div id="root"></div></body></html>'),
            ("https://claude.com/customers/acme", b'<html><head><title>Acme | Claude</title></head><body><div id="root"></div></body></html>'),
            ("https://www.anthropic.com/news/widget", b'<html><head><title>Widget | Anthropic</title></head><body><div id="root"></div></body></html>'),
            ("https://www.anthropic.com/news/widget", b'<html><body><div id="root"></div></body></html>'),
            ("https://www.anthropic.com/news/widget", b'<html><body><main><h1>Only Heading</h1><div id="root"></div></main></body></html>'),
            ("https://claude.dev/blog/x/", b'<html><head><title>Unclosed</head><body></body></html>'),
            ("https://claude.dev/blog/x/", b'<html><body>truncated'),
        )
        for u, body in cases:
            res = h.page(u, body, DATE)
            self.assertEqual(res["state"], "failed", (u, body, res))
            self.assertTrue(res.get("retryable"), (u, body, res))
        ok_attr = h.page("https://claude.com/customers/attr",
                         b'<html><head><title data-next-head="">Attr Title</title></head><body><main><p>Real article body text here.</p></main></body></html>',
                         DATE)
        self.assertEqual(ok_attr["state"], "ok", ok_attr)
        self.assertEqual(ok_attr["title"], "Attr Title")

    def test_copied_page_redirect_and_out_of_scope_redirect_refused(self):
        TestAnthropic.fixture(self)
        copied_url = "https://www.anthropic.com/news/widget-copied"
        man_rows = common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
        copied_path = self.repo / "anthropic/writing/news/widget-copied.md"
        orig_bytes = b'---\ntitle: "Copied"\nurl: https://www.anthropic.com/news/widget-copied\nkind: news\ndate_published: "2026-11-01"\ndate_copied: "2026-11-01"\nroute: direct\n---\n\n# Copied\n\nOriginal body.\n'
        copied_path.write_bytes(orig_bytes)
        src_rows = common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")
        src_rows.append({"url": copied_url, "kind": "news", "title": "Copied", "date_published": "2026-11-01", "path": "anthropic/writing/news/widget-copied.md"})
        common.write_jsonl(self.repo / "anthropic/index/sources.jsonl", sorted(src_rows, key=lambda r: r["url"]))
        man_rows.append({"path": "anthropic/writing/news/widget-copied.md", "sha256": sha(orig_bytes), "class": "writing", "source": copied_url, "copied": "2026-11-01", "title": "Copied", "former": []})
        common.write_jsonl(self.repo / "anthropic/index/manifest.jsonl", sorted(man_rows, key=lambda r: r["path"]))

        oos_url = "https://claude.com/customers/redirect-out"
        new_in_scope = "https://www.anthropic.com/news/widget-eight"
        pages = {
            anthropic.SITEMAPS[0]: (200, f'<urlset><url><loc>{copied_url}</loc><lastmod>2026-12-20</lastmod></url><url><loc>{new_in_scope}</loc></url></urlset>'),
            anthropic.SITEMAPS[1]: (200, f'<urlset><url><loc>{oos_url}</loc></url></urlset>'),
            anthropic.SITEMAPS[2]: (200, '<urlset><url><loc>https://claude.dev/blog/stub/</loc></url></urlset>'),
            # Copied page redirects to listing page (not in sources.jsonl)
            copied_url: (200, ARTICLE.replace("Eight", "Wrong"), "https://claude.com/customers"),
            # New page redirects out of scope (not in_scope)
            oos_url: (200, ARTICLE.replace("Eight", "Pricing"), "https://claude.com/pricing"),
            new_in_scope: (200, ARTICLE),
        }
        self.cache = self.tmp / "redir"
        # Run discover/diff/fetch/convert/apply
        code, out = self.run_all(["--source", "anthropic", "--apply"], self._rw(pages))
        self.assertEqual(code, 0)
        self.assertIn("check: not run (run ap check or GitHub rust)", out)
        self.assertIn("render anthropic: exit 0", out)
        self.assertEqual(copied_path.read_bytes(), orig_bytes)
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "anthropic/converted.jsonl")}
        self.assertEqual(conv[copied_url]["state"], "failed")
        self.assertIn("redirected", conv[copied_url]["reason"])
        self.assertEqual(conv[oos_url]["state"], "failed")
        self.assertIn("out of scope", conv[oos_url]["reason"])

    def test_multiple_new_urls_redirecting_to_one_new_page_single_copy_with_alias(self):
        TestAnthropic.fixture(self)
        canon = "https://www.anthropic.com/news/widget-canon"
        alt1 = "https://www.anthropic.com/news/widget-old-1"
        alt2 = "https://www.anthropic.com/news/widget-old-2"
        pages = {
            anthropic.SITEMAPS[0]: (200, f'<urlset><url><loc>{canon}</loc></url><url><loc>{alt1}</loc></url><url><loc>{alt2}</loc></url></urlset>'),
            anthropic.SITEMAPS[1]: (200, '<urlset><url><loc>https://claude.com/customers/stub</loc></url></urlset>'),
            anthropic.SITEMAPS[2]: (200, '<urlset><url><loc>https://claude.dev/blog/stub/</loc></url></urlset>'),
            canon: (200, ARTICLE.replace("Eight", "Canon")),
            alt1: (200, ARTICLE.replace("Eight", "Canon"), canon),
            alt2: (200, ARTICLE.replace("Eight", "Canon"), canon + "/"),
        }
        self.cache = self.tmp / "dedup"
        code, out = self.run_all(["--source", "anthropic", "--apply"], self._rw(pages))
        self.assertEqual(code, 0)
        self.assertIn("check: not run (run ap check or GitHub rust)", out)
        self.assertIn("render anthropic: exit 0", out)
        man = [r for r in common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl") if "widget-canon" in r.get("path", "") or "widget-old" in r.get("path", "")]
        self.assertEqual(len(man), 1, man)
        aliases = set(man[0].get("aliases") or [])
        self.assertEqual(aliases, {alt1, alt2}, man)

    def test_trailing_slash_normalization_redirect_order_copied_slash_alias_and_slug_collision(self):
        TestAnthropic.fixture(self)
        copied_url = "https://www.anthropic.com/news/existing-one"
        copied_rel = "anthropic/writing/news/existing-one.md"
        orig = (b'---\ntitle: "Existing"\nurl: https://www.anthropic.com/news/existing-one\nkind: news\n'
                b'date_published: "2026-11-01"\ndate_copied: "2026-11-01"\nroute: direct\n---\n\n# Existing\n\nBody.\n')
        write(self.repo, copied_rel, orig)
        srows = common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")
        srows.append({"url": copied_url, "kind": "news", "title": "Existing", "date_published": "2026-11-01", "path": copied_rel})
        common.write_jsonl(self.repo / "anthropic/index/sources.jsonl", sorted(srows, key=lambda r: r["url"]))
        mrows = common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
        mrows.append({"path": copied_rel, "sha256": sha(orig), "class": "writing", "source": copied_url,
                      "copied": "2026-11-01", "title": "Existing", "former": []})
        common.write_jsonl(self.repo / "anthropic/index/manifest.jsonl", sorted(mrows, key=lambda r: r["path"]))

        a_old = "https://www.anthropic.com/news/a-old"
        z_canon = "https://www.anthropic.com/news/z-canon"
        self_x = "https://www.anthropic.com/news/self-x"
        old_to_existing = "https://www.anthropic.com/news/existing-alias"
        feat_dup = "https://www.anthropic.com/features/shared-slug"
        inst_dup = "https://www.anthropic.com/institute/shared-slug"
        pages = {
            anthropic.SITEMAPS[0]: (200, (
                f'<urlset><url><loc>{copied_url}</loc><lastmod>2026-11-01</lastmod></url>'
                f'<url><loc>{a_old}</loc></url><url><loc>{z_canon}</loc></url>'
                f'<url><loc>{self_x}</loc></url><url><loc>{old_to_existing}</loc></url>'
                f'<url><loc>{feat_dup}</loc></url><url><loc>{inst_dup}</loc></url></urlset>'
            )),
            anthropic.SITEMAPS[1]: (200, '<urlset><url><loc>https://claude.com/customers/stub</loc></url></urlset>'),
            anthropic.SITEMAPS[2]: (200, '<urlset><url><loc>https://claude.dev/blog/stub/</loc></url></urlset>'),
            a_old: (200, ARTICLE.replace("Eight", "Z Canon"), z_canon + "/"),
            z_canon: (200, ARTICLE.replace("Eight", "Z Canon"), z_canon),
            self_x: (200, ARTICLE.replace("Eight", "Self X"), self_x + "/"),
            old_to_existing: (200, ARTICLE.replace("Eight", "Existing"), copied_url + "/"),
            feat_dup: (200, ARTICLE.replace("Eight", "Feat Body")),
            inst_dup: (200, ARTICLE.replace("Eight", "Inst Body")),
        }
        self.cache = self.tmp / "adv2"
        code, out = self.run_all(["--source", "anthropic", "--apply"], self._rw(pages))
        self.assertEqual(code, 0)
        self.assertIn("check: not run (run ap check or GitHub rust)", out)
        self.assertIn("render anthropic: exit 0", out)
        man = {r["path"]: r for r in common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")}
        z_rows = [r for r in man.values() if "z-canon" in r.get("path", "") or "a-old" in r.get("path", "")]
        self.assertEqual(len(z_rows), 1, z_rows)
        self.assertEqual(z_rows[0]["source"], z_canon)
        self.assertEqual(set(z_rows[0].get("aliases") or []), {a_old})
        sx_rows = [r for r in man.values() if "self-x" in r.get("path", "")]
        self.assertEqual(sx_rows[0]["source"], self_x)
        self.assertIn(old_to_existing, man[copied_rel].get("aliases") or [])
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "anthropic/converted.jsonl")}
        self.assertEqual(conv[old_to_existing]["state"], "alias")
        dup_rows = sorted([r for r in man.values() if "shared-slug" in r.get("path", "")], key=lambda r: r["source"])
        self.assertEqual(len(dup_rows), 2, dup_rows)
        by_src = {r["source"]: (self.repo / r["path"]).read_text(encoding="utf-8") for r in dup_rows}
        self.assertIn("Feat Body", by_src[feat_dup])
        self.assertIn("Inst Body", by_src[inst_dup])

    def test_copied_vs_new_slug_collision_both_orders(self):
        feat_url = "https://www.anthropic.com/features/shared-slug"
        inst_url = "https://www.anthropic.com/institute/shared-slug"
        existing_rel = "anthropic/writing/other/shared-slug.md"
        for label, copied_url, copied_body, new_url, new_body in (
            ("institute_copied_features_new", inst_url, "Inst Body", feat_url, "Feat Body"),
            ("features_copied_institute_new", feat_url, "Feat Body", inst_url, "Inst Body"),
        ):
            with self.subTest(order=label):
                self.repo = self.tmp / f"col-repo-{label}"
                self.repo.mkdir()
                self.cache = self.tmp / f"col-cache-{label}"
                TestAnthropic.fixture(self)
                res = anthropic.html().page(copied_url, ARTICLE.replace("Eight", copied_body).encode(), DATE)
                self.assertEqual(res["state"], "ok", res)
                orig = res["data"]
                write(self.repo, existing_rel, orig)
                srows = common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")
                srows.append({"url": copied_url, "kind": res["kind"], "title": res["title"],
                              "date_published": res["date_published"], "path": existing_rel})
                common.write_jsonl(self.repo / "anthropic/index/sources.jsonl", sorted(srows, key=lambda r: r["url"]))
                mrows = common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
                mrows.append({"path": existing_rel, "sha256": sha(orig), "class": "writing", "source": copied_url,
                              "copied": "2026-11-01", "title": res["title"], "former": []})
                common.write_jsonl(self.repo / "anthropic/index/manifest.jsonl", sorted(mrows, key=lambda r: r["path"]))
                subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", "--render"],
                               cwd=self.repo, capture_output=True)
                write(self.repo, "SHA256SUMS",
                      "".join(f"{h}  {p}\n" for p, h in sorted(tree(self.repo).items()) if p != "SHA256SUMS"))

                pages = {
                    anthropic.SITEMAPS[0]: (200, (
                        f'<urlset><url><loc>{copied_url}</loc><lastmod>2026-12-20</lastmod></url>'
                        f'<url><loc>{new_url}</loc></url></urlset>'
                    )),
                    anthropic.SITEMAPS[1]: (200, '<urlset><url><loc>https://claude.com/customers/stub</loc></url></urlset>'),
                    anthropic.SITEMAPS[2]: (200, '<urlset><url><loc>https://claude.dev/blog/stub/</loc></url></urlset>'),
                    copied_url: (200, ARTICLE.replace("Eight", copied_body)),
                    new_url: (200, ARTICLE.replace("Eight", new_body)),
                }
                code, out = self.run_all(["--source", "anthropic", "--apply"], self._rw(pages))
                self.assertEqual(code, 0, out)
                self.assertIn("check: not run (run ap check or GitHub rust)", out)
                self.assertIn("render anthropic: exit 0", out)
                plan = {e["url"]: e for e in common.read_jsonl(self.cache / "anthropic/plan.jsonl")}
                self.assertEqual(plan[copied_url]["state"], "unchanged", plan)
                self.assertEqual(plan[new_url]["state"], "new", plan)
                man = [r for r in common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
                       if "shared-slug" in r.get("path", "")]
                self.assertEqual(len(man), 2, man)
                by_src = {r["source"]: (self.repo / r["path"]).read_text(encoding="utf-8") for r in man}
                self.assertIn(copied_body, by_src[copied_url])
                self.assertNotIn(new_body, by_src[copied_url])
                self.assertIn(new_body, by_src[new_url])
                self.assertNotIn(copied_body, by_src[new_url])


class TestRefreshPart1Common(Base):
    def test_atomic_write_preserves_mode_or_0644_and_write_jsonl(self):
        new_f = self.tmp / "new.txt"
        common.atomic_write_text(new_f, "a\n")
        self.assertEqual(new_f.stat().st_mode & 0o777, 0o644)
        f640 = self.tmp / "keep.jsonl"
        f640.write_text("{}\n", encoding="utf-8")
        f640.chmod(0o640)
        common.write_jsonl(f640, [{"k": 1}])
        self.assertEqual(f640.stat().st_mode & 0o777, 0o640)

    def test_read_jsonl_names_file_on_utf8_json_and_non_dict(self):
        bad_json = self.tmp / "bad.jsonl"
        bad_json.write_bytes(b"{trunc")
        with self.assertRaises(ValueError) as cm:
            common.read_jsonl(bad_json)
        self.assertIn("bad.jsonl:1", str(cm.exception))
        bad_utf8 = self.tmp / "utf8.jsonl"
        bad_utf8.write_bytes(b"\xff\xfe")
        with self.assertRaises(ValueError) as cm2:
            common.read_jsonl(bad_utf8)
        self.assertIn("utf8.jsonl", str(cm2.exception))
        non_dict = self.tmp / "list.jsonl"
        non_dict.write_text("[]\n", encoding="utf-8")
        with self.assertRaises(ValueError) as cm3:
            common.read_jsonl(non_dict)
        self.assertIn("list.jsonl:1", str(cm3.exception))

    def test_corrupt_orphan_non_int_meta_and_invalidate_order(self):
        w = Web({DOCS + "/foundry/": (200, "ok"), "https://x.example/robots.txt": (404, "")})
        hp = common.Http(self.cache / "http", get=w)
        dest = self.cache / "http/page.html"
        hp.fetch(DOCS + "/foundry/", dest)
        meta_path = dest.with_name(dest.name + ".meta.json")
        hp_off = common.Http(self.cache / "http", get=w, offline=True)
        # Corrupt meta
        meta_path.write_bytes(b"{bad")
        self.assertIsNone(hp_off.fetch(DOCS + "/foundry/", dest))
        self.assertEqual(hp.fetch(DOCS + "/foundry/", dest)["status"], 200)
        # Orphan meta (200 with missing body)
        dest.unlink()
        self.assertIsNone(hp_off.fetch(DOCS + "/foundry/", dest))
        self.assertEqual(hp.fetch(DOCS + "/foundry/", dest)["status"], 200)
        self.assertTrue(dest.is_file())
        # Non-int status
        meta_path.write_text('{"status": "200"}', encoding="utf-8")
        self.assertIsNone(hp_off.fetch(DOCS + "/foundry/", dest))
        # Invalidate unlinks meta first (even if second unlink fails) and is no-op offline
        hp.fetch(DOCS + "/foundry/", dest)
        hp_off.invalidate(dest)
        self.assertTrue(meta_path.is_file())
        calls = {"n": 0}
        orig_unlink = pathlib.Path.unlink
        def flaky_unlink(self_p, *a, **kw):
            calls["n"] += 1
            if calls["n"] == 2:
                raise OSError("boom")
            return orig_unlink(self_p, *a, **kw)
        pathlib.Path.unlink = flaky_unlink
        try:
            with self.assertRaises(OSError):
                hp.invalidate(dest)
        finally:
            pathlib.Path.unlink = orig_unlink
        self.assertFalse(meta_path.exists())

    def test_transient_status_not_cached_and_curl_nonzero_is_none(self):
        self.assertTrue(common.is_transient_status(None))
        self.assertTrue(common.is_transient_status(429))
        self.assertTrue(common.is_transient_status(503))
        self.assertFalse(common.is_transient_status(404))
        w = Web({"https://x.example/robots.txt": (404, ""), "https://x.example/a": (503, "busy")})
        hp = common.Http(self.cache / "http", get=w)
        dest = self.cache / "http/a.html"
        self.assertEqual(hp.fetch("https://x.example/a", dest)["status"], 503)
        self.assertFalse(dest.with_name(dest.name + ".meta.json").exists())
        # curl_get non-zero exit returns status None
        import unittest.mock as mock
        fake_done = mock.Mock(returncode=28, stdout="200\thttps://x.example/a\ttext/html", stderr="timeout")
        with mock.patch.object(common.subprocess, "run", return_value=fake_done):
            st, _, _, body = common.curl_get("https://x.example/a")
        self.assertIsNone(st)
        self.assertEqual(body, b"")

    def test_convert_exception_is_per_page_retryable_and_retries(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        w = dict(docs_site())
        # Stub convert_one to raise on links/ only during first run
        orig = docs.convert_one
        bad = {DOCS + "/foundry/ontology/links/"}
        failed_once = {"done": False}
        def flaky_convert(ctx, f, rec, entry):
            if f["url"] in bad and not failed_once["done"]:
                failed_once["done"] = True
                raise TypeError("boom in parser")
            return orig(ctx, f, rec, entry)
        docs.convert_one = flaky_convert
        import unittest.mock as mock
        try:
            with mock.patch.object(refresh_all, "finish", return_value=(True, "not run (run ap check or GitHub rust)")) as fin:
                code, out = self.run_all(["--source", "palantir-docs", "--recheck", "--apply"], Web(w))
                self.assertEqual(code, 1)
                self.assertEqual(fin.call_count, 1)
                self.assertIn("boom in parser", out)
                self.assertIn(DOCS + "/foundry/ontology/links/", out)
                self.assertIn("failed 1", out.split("summary:", 1)[1])
                conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
                self.assertEqual(conv[DOCS + "/foundry/ontology/links/"]["state"], "failed")
                self.assertTrue(conv[DOCS + "/foundry/ontology/links/"]["retryable"])
                self.assertEqual(conv[DOCS + "/foundry/ontology/objects/"]["state"], "ok")
                self.assertEqual(conv[DOCS + "/foundry/ontology/overview/"]["state"], "ok")
                plan = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
                self.assertEqual(plan[DOCS + "/foundry/ontology/links/"]["state"], "failed")
                self.assertTrue(plan[DOCS + "/foundry/ontology/links/"].get("retryable"))
                # Other converted pages were still applied; failing page was not written
                self.assertIn(b"Objects, changed.", (self.repo / "palantir/docs/foundry/ontology/objects.md").read_bytes())
                self.assertFalse((self.repo / "palantir/docs/foundry/ontology/links.md").exists())
                # Next run retries and succeeds with exit 0
                code2, out2 = self.run_all(["--source", "palantir-docs", "--recheck", "--apply"], Web(w))
                self.assertEqual(code2, 0, out2)
                self.assertEqual(fin.call_count, 2)
                conv2 = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
                self.assertEqual(conv2[DOCS + "/foundry/ontology/links/"]["state"], "ok")
                self.assertTrue((self.repo / "palantir/docs/foundry/ontology/links.md").is_file())
                self.assertNotIn("failed", out2.split("summary:", 1)[1])
        finally:
            docs.convert_one = orig

    def test_transient_503_stays_failed_retryable_in_plan_and_retries(self):
        docs_repo(self.repo)
        links = DOCS + "/foundry/ontology/links/"
        w = dict(docs_site())
        w[links] = (503, b"busy")
        code, out = self.run_all(["--source", "palantir-docs"], Web(w))
        self.assertEqual(code, 1)
        plan = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan[links]["state"], "failed")
        self.assertEqual(plan[links]["reason"], "http 503")
        self.assertTrue(plan[links].get("retryable"))
        self.assertIn("failed 1", out.split("summary:", 1)[1])
        # Next online run retries the retryable failed row and succeeds
        w2 = dict(docs_site())
        code2, out2 = self.run_all(["--source", "palantir-docs"], Web(w2))
        self.assertEqual(code2, 0)
        plan2 = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan2[links]["state"], "new")
        self.assertTrue(plan2[links].get("copy"))
        self.assertNotIn("failed", out2.split("summary:", 1)[1])

    def test_copied_page_convert_error_then_503_is_never_dropped(self):
        docs_repo(self.repo)
        obj = DOCS + "/foundry/ontology/objects/"
        links = DOCS + "/foundry/ontology/links/"
        orig = docs.convert_one
        def fail_obj(ctx, f, rec, entry):
            if f["url"] == obj:
                raise ValueError("transient parse error")
            return orig(ctx, f, rec, entry)
        docs.convert_one = fail_obj
        try:
            code1, out1 = self.run_all(["--source", "palantir-docs", "--recheck"], Web(docs_site()))
            self.assertEqual(code1, 1)
            self.assertIn("failed 1", out1.split("summary:", 1)[1])
            plan1 = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
            self.assertEqual(plan1[obj]["state"], "failed")
            self.assertTrue(plan1[obj].get("retryable"))
        finally:
            docs.convert_one = orig
        # Next online --no-recheck run: objects refetches and gets 503 while links succeeds
        # so converted.jsonl is rewritten without objects.
        w2 = dict(docs_site())
        w2[obj] = (503, b"busy")
        code2, _ = self.run_all(["--source", "palantir-docs", "--no-recheck"], Web(w2))
        self.assertEqual(code2, 1)
        conv2 = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        self.assertNotIn(obj, conv2)
        self.assertEqual(conv2[links]["state"], "ok")
        plan2 = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertIn(obj, plan2)
        self.assertEqual(plan2[obj]["state"], "failed")
        self.assertEqual(plan2[obj]["reason"], "http 503")
        self.assertTrue(plan2[obj].get("retryable"))
        # Third online --no-recheck run: objects succeeds and is compared as changed
        code3, _ = self.run_all(["--source", "palantir-docs", "--no-recheck"], Web(docs_site()))
        self.assertEqual(code3, 0)
        plan3 = {e["url"]: e for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan3[obj]["state"], "changed")

    def test_wayback_http_none_is_retryable(self):
        post = "https://blog.palantir.com/offline-post-0123456789ab"
        self.assertTrue(common.is_transient_fetch({"url": post, "state": "failed", "reason": "wayback http None"}))
        class Source:
            NAME, COMPLETE, RECHECK, ROOT = "wtest", False, False, None
            known = staticmethod(lambda ctx: {})
            in_scope = staticmethod(lambda url: True)
            wants_recheck = staticmethod(lambda ctx, item, rec: False)
            compare = staticmethod(lambda ctx, rec, conv: "unchanged")
            fetch_one = staticmethod(lambda ctx, e: {"url": e["url"], "state": "ok"})
        ctx, _ = self.ctx(Source, Web({}))
        common.write_jsonl(ctx.dir / "discovered.jsonl", [{"url": post, "kind": "blog", "date": None}])
        common.write_jsonl(ctx.dir / "fetched.jsonl", [{"url": post, "state": "failed", "reason": "wayback http None"}])
        plan = {e["url"]: e for e in common.diff(ctx)}
        self.assertEqual(plan[post]["state"], "failed")
        self.assertTrue(plan[post].get("retryable"))
        fetched = common.fetch(ctx)
        self.assertEqual(fetched, [{"url": post, "state": "ok"}])

    def test_adversary_p1_fixes(self):
        # U+2028 round-trip in write_jsonl / read_jsonl
        u2028 = self.tmp / "sep.jsonl"
        common.write_jsonl(u2028, [{"title": "a\u2028b"}])
        self.assertEqual(common.read_jsonl(u2028), [{"title": "a\u2028b"}])
        # robots.txt disallows is permanent, not transient; bool/600 not transient
        self.assertFalse(common.is_transient_fetch({"url": "https://x.example/p", "status": None, "reason": "robots.txt disallows"}))
        self.assertFalse(common.is_transient_fetch({"url": "https://x.example/p", "status": 404, "reason": "http 500 text"}))
        self.assertTrue(common.is_transient_fetch({"url": "https://x.example/p", "reason": "wayback http 503"}))
        self.assertFalse(common.is_transient_status(True))
        self.assertFalse(common.is_transient_status(600))
        # Missing status key and truncated body rejected offline
        w = Web({"https://x.example/robots.txt": (404, ""), "https://x.example/p": (200, "hello")})
        hp = common.Http(self.cache / "http", get=w)
        hp_off = common.Http(self.cache / "http", get=w, offline=True)
        dest = self.cache / "http/p2.html"
        hp.fetch("https://x.example/p", dest)
        meta_path = dest.with_name(dest.name + ".meta.json")
        dest.write_bytes(b"hi")  # truncated vs bytes=5
        self.assertIsNone(hp_off.fetch("https://x.example/p", dest))
        meta_path.write_text("{}", encoding="utf-8")
        self.assertIsNone(hp_off.fetch("https://x.example/p", dest))
        # Transient robots.txt failure is not cached for the whole process
        calls = {"n": 0}
        def flaky_robots(url):
            calls["n"] += 1
            if "robots.txt" in url and calls["n"] == 1:
                return 503, url, "", b""
            if "robots.txt" in url:
                return 404, url, "", b""
            return 200, url, "text/html", b"ok"
        hp_r = common.Http(self.cache / "http2", get=flaky_robots)
        self.assertFalse(hp_r.allowed("https://r.example/a"))
        self.assertTrue(hp_r.allowed("https://r.example/a"))
        # Shared discover/feed.xml is not invalidated on RSS retry
        import types
        src_dir = self.cache / "src"
        feed_file = src_dir / "discover/feed.xml"
        feed_file.parent.mkdir(parents=True, exist_ok=True)
        feed_file.write_text("<rss/>", encoding="utf-8")
        feed_meta = feed_file.with_name("feed.xml.meta.json")
        feed_meta.write_text('{"status": 200, "bytes": 6}', encoding="utf-8")
        common.write_jsonl(src_dir / "plan.jsonl", [{"url": "https://r.example/post", "state": "recheck"}])
        common.write_jsonl(src_dir / "fetched.jsonl", [{"url": "https://r.example/post", "state": "ok", "route": "rss", "file": str(feed_file), "retryable": True}])
        fake_src = types.SimpleNamespace(NAME="src", fetch_one=lambda ctx, e: {"url": e["url"], "state": "ok"})
        ctx = types.SimpleNamespace(dir=src_dir, http=hp_r, source=fake_src, dry_run=False, limit=None, show=5, say=lambda *a, **k: None)
        common.fetch(ctx)
        self.assertTrue(feed_file.is_file())
        self.assertTrue(feed_meta.is_file())

    def test_transient_robots_503_retries_while_real_disallow_stays_permanent(self):
        def make_source(target_url):
            class Source:
                NAME, COMPLETE, RECHECK, ROOT = "rtest", False, False, None
                discover = staticmethod(lambda ctx: [{"url": target_url, "kind": "page", "date": None}])
                known = staticmethod(lambda ctx: {})
                in_scope = staticmethod(lambda url: True)
                wants_recheck = staticmethod(lambda ctx, item, rec: False)
                compare = staticmethod(lambda ctx, rec, conv: "unchanged")
                convert_one = staticmethod(lambda ctx, f, rec, e: {"state": "ok", "files": {}})

                @staticmethod
                def fetch_one(ctx, entry):
                    meta = ctx.http.fetch(entry["url"], ctx.dir / "raw.html")
                    if meta is None:
                        return {"url": entry["url"], "state": "failed", "reason": "not fetched (offline)"}
                    ok = meta.get("status") == 200
                    rec = {"url": entry["url"], "state": "ok" if ok else "failed", "status": meta.get("status")}
                    if not ok and meta.get("reason"):
                        rec["reason"] = meta["reason"]
                    return rec

            return Source

        # Part A: transient 503 on robots.txt must NOT become permanent "robots.txt disallows"
        page_a = "https://r.example/page"
        src_a = make_source(page_a)
        web1 = Web({"https://r.example/robots.txt": (503, ""), page_a: (200, "ok")})
        ctx1, _ = self.ctx(src_a, web1)
        common.discover(ctx1)
        common.diff(ctx1)
        common.fetch(ctx1)
        common.diff(ctx1)
        f1 = {r["url"]: r for r in common.read_jsonl(ctx1.dir / "fetched.jsonl")}[page_a]
        self.assertEqual(f1["state"], "failed")
        self.assertNotEqual(f1.get("reason"), "robots.txt disallows")
        self.assertTrue(common.is_transient_fetch(f1), f1)
        self.assertTrue(common.is_transient_fetch({"url": page_a, "state": "failed", "reason": f1.get("reason")}), f1)
        self.assertNotIn(page_a, web1.calls)

        web2 = Web({"https://r.example/robots.txt": (200, "User-agent: *\nAllow: /\n"), page_a: (200, "ok")})
        ctx2, _ = self.ctx(src_a, web2)
        common.diff(ctx2)
        common.fetch(ctx2)
        f2 = {r["url"]: r for r in common.read_jsonl(ctx2.dir / "fetched.jsonl")}[page_a]
        self.assertEqual(f2["state"], "ok", f2)

        # Part B: real Disallow in robots.txt stays final and page is never fetched
        self.cache = self.tmp / "cache-disallow"
        page_b = "https://d.example/private/p"
        src_b = make_source(page_b)
        web_d1 = Web({"https://d.example/robots.txt": (200, "User-agent: *\nDisallow: /private/\n"), page_b: (200, "secret")})
        ctx_d1, _ = self.ctx(src_b, web_d1)
        common.discover(ctx_d1)
        common.diff(ctx_d1)
        common.fetch(ctx_d1)
        common.diff(ctx_d1)
        fd1 = {r["url"]: r for r in common.read_jsonl(ctx_d1.dir / "fetched.jsonl")}[page_b]
        self.assertEqual(fd1["state"], "failed")
        self.assertEqual(fd1.get("reason"), "robots.txt disallows")
        self.assertFalse(common.is_transient_fetch(fd1))
        self.assertNotIn(page_b, web_d1.calls)

        web_d2 = Web({"https://d.example/robots.txt": (200, "User-agent: *\nAllow: /\n"), page_b: (200, "secret")})
        ctx_d2, _ = self.ctx(src_b, web_d2)
        common.diff(ctx_d2)
        common.fetch(ctx_d2)
        plan_d2 = {r["url"]: r for r in common.read_jsonl(ctx_d2.dir / "plan.jsonl")}[page_b]
        self.assertEqual(plan_d2["state"], "failed")
        self.assertEqual(plan_d2.get("reason"), "robots.txt disallows")
        self.assertNotIn(page_b, web_d2.calls)


if __name__ == "__main__":
    unittest.main()
