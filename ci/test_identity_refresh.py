"""A refresh records what it observes about a copy instead of adding a second one (specs/refresh.md
R20 to R23, specs/palantir.md R56 and R62).

Each test replays one refresh through tools/refresh_all.py, with a stand-in for curl that answers each
URL from a dictionary (redirects included) and no network, on a scratch copy of an invented fixture
(ci/fixtures/anthropic/valid or ci/fixtures/palantir/valid) with a few copies added here: an arrival,
a page redirecting to a copied URL, a retitled blog post, a removal, a relisting and a revision of each
kind. It asserts the registry rows written and that the checkers accept them.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFRESH = ROOT / "tools" / "refresh"
DATE = "2026-12-05"
COPIED = "2026-11-01"
IDENTITY = ("item", "aliases", "publisher_state", "duplicate_of")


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
anthropic = common.load("anthropic")
blog = common.load("palantir_blog")
tool = load("refresh_tool_identity_test", ROOT / "tools" / "refresh.py")


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


class Web:
    """A stand-in for curl: url -> (status, body[, final url after redirects]); every call recorded."""

    def __init__(self, pages):
        self.pages = dict(pages)
        self.calls = []

    def __call__(self, url):
        self.calls.append(url)
        if url in self.pages:
            status, body, *final = self.pages[url]
            return status, (final or [url])[0], "text/html", body if isinstance(body, bytes) else body.encode()
        return 404, url, "text/html", b"not found"


def article(title, text):
    return ('<html><head><title>x</title><script type="application/ld+json">'
            + json.dumps({"@type": "NewsArticle", "headline": title, "datePublished": "2026-10-01T00:00:00.000Z"})
            + f'</script></head><body><main><article class="abcdef_Article x"><h1>{title}</h1>'
            f'<p>{text}</p></article></main></body></html>').encode()


def write(root, rel, data):
    f = pathlib.Path(root) / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data if isinstance(data, bytes) else data.encode())


def tree(root):
    return {p.relative_to(root).as_posix(): sha(p.read_bytes()) for p in sorted(pathlib.Path(root).rglob("*"))
            if p.is_file()}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.repo = self.tmp / "repo"
        self.cache = self.tmp / "cache"

    def scratch(self, fixture):
        shutil.copytree(ROOT / "ci" / "fixtures" / fixture / "valid", self.repo)
        (self.repo / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py"):
            shutil.copy2(ROOT / "ci" / name, self.repo / "ci" / name)
        (self.repo / "tools").mkdir()
        shutil.copy2(ROOT / "tools" / "refresh.py", self.repo / "tools" / "refresh.py")
        write(self.repo, "check", "#!/bin/sh\nset -eu\ncd \"$(dirname \"$0\")\"\npython3 -I -B ci/check_palantir.py\n"
                                  "python3 -I -B ci/check_anthropic.py\necho \"check: ok\"\n")
        (self.repo / "check").chmod(0o755)

    def manifest(self, root):
        return {r["path"]: r for r in common.read_jsonl(self.repo / f"{root}/index/manifest.jsonl")}

    def add_copy(self, root, rel, url, data, kind, title, **members):
        write(self.repo, rel, data)
        rows = list(self.manifest(root).values())
        rows.append(dict({"path": rel, "sha256": sha(data), "class": "writing", "source": url, "copied": COPIED,
                          "title": title, "former": []}, **members))
        common.write_jsonl(self.repo / f"{root}/index/manifest.jsonl", sorted(rows, key=lambda r: r["path"].encode()))
        src = common.read_jsonl(self.repo / f"{root}/index/sources.jsonl")
        src.append({"url": url, "kind": kind, "title": title, "date_published": "2026-10-01", "path": rel})
        common.write_jsonl(self.repo / f"{root}/index/sources.jsonl", sorted(src, key=lambda r: r["url"].encode()))

    def add_raw(self, root, rel, data):
        write(self.repo, rel, data)
        rows = list(self.manifest(root).values())
        rows.append({"path": rel, "sha256": sha(data), "class": "raw", "source": None, "copied": None, "title": None,
                     "former": []})
        common.write_jsonl(self.repo / f"{root}/index/manifest.jsonl", sorted(rows, key=lambda r: r["path"].encode()))

    def seal(self, root):
        """Render the root, give the index files their sha256, and write SHA256SUMS of the tree."""
        rows = list(self.manifest(root).values())
        for r in rows:
            if r["class"] == "index" and r.get("sha256") and (self.repo / r["path"]).is_file():
                r["sha256"] = sha((self.repo / r["path"]).read_bytes())
        common.write_jsonl(self.repo / f"{root}/index/manifest.jsonl", rows)
        done = subprocess.run([sys.executable, "-I", "-B", f"ci/check_{root}.py", "--render"], cwd=self.repo,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-1500:])
        write(self.repo, "SHA256SUMS", "".join(f"{h}  {p}\n" for p, h in sorted(tree(self.repo).items(), key=lambda kv: kv[0].encode())
                                               if p != "SHA256SUMS"))

    def run_all(self, argv, web):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = refresh_all.main(["--cache", str(self.cache), "--date", DATE] + argv, repo=self.repo,
                                    http=common.Http(self.cache / "http", get=web))
        self.assertEqual(code, 0)
        return out.getvalue()

    def assert_sums(self):
        for line in (self.repo / "SHA256SUMS").read_text().splitlines():
            digest, rel = line.split("  ", 1)
            self.assertEqual(sha((self.repo / rel).read_bytes()), digest, rel)

    def items(self, root):
        return {r["path"]: r for r in common.read_jsonl(self.repo / f"{root}/index/items.jsonl")}


class TestAnthropic(Base):
    """One refresh of the root anthropic/: every observation but the retitled post."""
    W = "https://www.anthropic.com/news/"
    ALPHA, ALPHA_NEW = W + "alpha", W + "alpha-launch"  # the new URL redirects to the copied one
    BETA = W + "beta"  # removed: not in the sitemap, which is complete
    GAMMA = W + "gamma"  # removed before, listed again
    DELTA, EPSILON, ZETA = W + "delta", W + "epsilon", W + "zeta"  # revisions: publisher, rendition, no kind
    ETA = W + "eta"  # an arrival

    def page(self, url, html):
        return anthropic.html().page(url, html, COPIED)["data"]

    def setUp(self):
        super().setUp()
        self.scratch("anthropic")
        self.html = {u: article(u.rsplit("/", 1)[1].title(), f"The text of {u.rsplit('/', 1)[1]}.")
                     for u in (self.ALPHA, self.BETA, self.GAMMA, self.DELTA, self.EPSILON, self.ZETA, self.ETA)}
        self.revised = {u: article(u.rsplit("/", 1)[1].title(), "The text, as the publisher revised it.")
                        for u in (self.DELTA, self.ZETA)}
        for u in (self.ALPHA, self.BETA, self.GAMMA, self.DELTA, self.EPSILON, self.ZETA):
            slug = u.rsplit("/", 1)[1]
            data = self.page(u, self.html[u])
            if u == self.EPSILON:
                data += b"\nA line of an older rendering.\n"
            members = {"publisher_state": "removed"} if u == self.GAMMA else {}
            self.add_copy("anthropic", f"anthropic/writing/news/{slug}.md", u, data, "news", slug.title(), **members)
        log = [{"url": u, "state": "ok", "status": 200, "sha256": sha(self.html[u]),
                "copy": f"anthropic/writing/news/{u.rsplit('/', 1)[1]}.md"} for u in (self.DELTA, self.EPSILON)]
        log += [{"url": "https://claude.com/customers/stub-keep", "state": "excluded"},
                {"url": "https://claude.dev/blog/stub-keep/", "state": "excluded"}]
        self.add_raw("anthropic", f"anthropic/raw/fetch-logs/refresh-{COPIED}-anthropic.jsonl", common.dump_jsonl(log))
        self.seal("anthropic")
        self.assertEqual(self.manifest("anthropic")[f"anthropic/writing/news/gamma.md"]["publisher_state"], "removed")

    def site(self):
        old = "<lastmod>2026-10-01</lastmod>"
        newer = "<lastmod>2026-12-01</lastmod>"
        locs = [(self.ALPHA, old), (self.ALPHA_NEW, newer), (self.GAMMA, old),
                (self.DELTA, newer), (self.EPSILON, newer), (self.ZETA, newer), (self.ETA, "<lastmod>2026-12-02</lastmod>")]
        sm = '<?xml version="1.0"?><urlset>' + "".join(f"<url><loc>{u}</loc>{m}</url>" for u, m in locs) + "</urlset>"
        return {anthropic.SITEMAPS[0]: (200, sm),
                anthropic.SITEMAPS[1]: (200, "<urlset><url><loc>https://claude.com/customers/stub-keep</loc></url></urlset>"),
                anthropic.SITEMAPS[2]: (200, "<urlset><url><loc>https://claude.dev/blog/stub-keep/</loc></url></urlset>"),
                self.ALPHA_NEW: (200, self.html[self.ALPHA], self.ALPHA),
                self.DELTA: (200, self.revised[self.DELTA]), self.EPSILON: (200, self.html[self.EPSILON]),
                self.ZETA: (200, self.revised[self.ZETA]), self.ETA: (200, self.html[self.ETA])}

    # R20, R22, R23 (and specs/palantir.md R62): the replay
    def test_a_refresh_writes_the_members_it_observes_and_the_kind_of_each_change(self):
        before = tree(self.repo)
        out = self.run_all(["--source", "anthropic"], Web(self.site()))
        self.assertIn("anthropic diff: new 1, alias 1, changed 3, removed 1, unlisted 4, excluded 2, failed 1", out)
        self.assertEqual(tree(self.repo), before)
        # --dry-run: the same counts, nothing written
        out = self.run_all(["--source", "anthropic", "--dry-run"], Web(self.site()))
        self.assertIn("anthropic apply (dry run): add 1, removed (kept, a reviewer decides) 1, replace 3", out)
        self.assertIn("anthropic apply records (dry run): alias 1, state 6", out)
        self.assertIn(f"  alias: {self.ALPHA_NEW}", out)
        self.assertIn(f"  state: {self.BETA} removed", out)
        self.assertIn(f"  state: {self.GAMMA} listed", out)
        self.assertEqual(tree(self.repo), before)
        # --apply
        out = self.run_all(["--source", "anthropic", "--apply"], Web(self.site()))
        self.assertIn("anthropic apply records: alias 1, state 6", out)
        self.assertTrue(out.rstrip().endswith("check: not run (run ap check or GitHub rust)"), out[-1500:])
        man = self.manifest("anthropic")
        news = "anthropic/writing/news/"
        # a redirect to a copied URL: an alias of that copy, no copy of its own
        self.assertEqual(man[news + "alpha.md"]["aliases"], [self.ALPHA_NEW])
        self.assertFalse((self.repo / (news + "alpha-launch.md")).exists())
        self.assertNotIn(self.ALPHA_NEW, {r["url"] for r in common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")})
        self.assertFalse(any(r["source"] == self.ALPHA_NEW for r in man.values()))
        # a removal, a relisting; a listed copy without the member left as it is; unlisted copies
        self.assertEqual(man[news + "beta.md"]["publisher_state"], "removed")
        self.assertTrue((self.repo / (news + "beta.md")).is_file())
        self.assertEqual(man[news + "gamma.md"]["publisher_state"], "listed")
        for rel in ("alpha.md", "delta.md", "epsilon.md", "zeta.md"):
            self.assertNotIn("publisher_state", man[news + rel])
        unlisted = {p for p, r in man.items() if r.get("publisher_state") == "unlisted"}
        self.assertEqual(unlisted, {"anthropic/writing/academy/intro.md", "anthropic/writing/engineering/crate-harness.md",
                                    "anthropic/writing/news/widget-launch.md",
                                    "anthropic/writing/resources/customer-stories/acme.md"})
        # an arrival: a copy, with none of the members
        self.assertEqual(man[news + "eta.md"]["source"], self.ETA)
        self.assertFalse(any(k in man[news + "eta.md"] for k in IDENTITY))
        self.assertFalse(any("duplicate_of" in r for r in man.values()))
        # the revisions: publisher, rendition, and no kind without the source's bytes on record
        changes = {c["path"]: c for c in common.read_jsonl(self.repo / "anthropic/index/changes.jsonl")}
        self.assertEqual(changes[news + "delta.md"].get("kind"), "publisher")
        self.assertEqual(changes[news + "epsilon.md"].get("kind"), "rendition")
        self.assertNotIn("kind", changes[news + "zeta.md"])
        self.assertEqual(set(changes[news + "zeta.md"]), {"path", "old_sha", "new_sha", "date"})
        for rel in ("delta.md", "epsilon.md", "zeta.md"):
            self.assertEqual(man[news + rel]["former_sha"], [changes[news + rel]["old_sha"]])
        # --render carried the members into items.jsonl; the sums hold
        items = self.items("anthropic")
        self.assertEqual(items[news + "alpha.md"]["aliases"], [self.ALPHA_NEW])
        self.assertEqual(items[news + "beta.md"]["publisher_state"], "removed")
        self.assertEqual(items[news + "gamma.md"]["publisher_state"], "listed")
        self.assertEqual(items[news + "eta.md"]["item"], self.ETA)
        self.assert_sums()
        # the same cache again: nothing more to record; the alias is listed through its copy
        written = tree(self.repo)
        out = self.run_all(["--source", "anthropic", "--dry-run"], Web(self.site()))
        self.assertNotIn("apply records", out)
        self.assertIn("anthropic diff (dry run): unchanged 4, removed 1, unlisted 4, excluded 2, failed 1", out)
        self.assertEqual(tree(self.repo), written)

    # R23: tools/refresh.py --source-sha256
    def test_tools_refresh_py_writes_the_kind_given_the_source_sha256(self):
        rel = "anthropic/writing/news/delta.md"
        write(self.tmp, "new.md", (self.repo / rel).read_bytes() + b"A correction.\n")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tool.main(["--root", "anthropic", rel, str(self.tmp / "new.md"), "--source-sha256", "xyz"],
                                       base=self.repo), 2)
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(tool.main(["--root", "anthropic", rel, str(self.tmp / "new.md"), "--date", DATE,
                                        "--source-sha256", sha(self.html[self.DELTA])], base=self.repo), 0)
        self.assertRegex(said.getvalue(), r"^refresh: anthropic/writing/news/delta.md [0-9a-f]{12} -> [0-9a-f]{12}\n$")
        rows = common.read_jsonl(self.repo / "anthropic/index/changes.jsonl")
        self.assertEqual([(r["path"], r.get("kind")) for r in rows], [(rel, "rendition")])
        # without --source-sha256: no kind
        rel = "anthropic/writing/news/epsilon.md"
        write(self.tmp, "new.md", (self.repo / rel).read_bytes() + b"A correction.\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(tool.main(["--root", "anthropic", rel, str(self.tmp / "new.md"), "--date", DATE],
                                       base=self.repo), 0)
        rows = {r["path"]: r for r in common.read_jsonl(self.repo / "anthropic/index/changes.jsonl")}
        self.assertNotIn("kind", rows[rel])
        done = subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", "--render"], cwd=self.repo,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-1500:])

    # R21: a record whose source a refresh changes keeps its item
    def test_a_refresh_that_writes_another_source_keeps_the_item(self):
        rel = "anthropic/writing/news/zeta.md"
        before = {r["item"] for r in self.items("anthropic").values()}
        line = tool.refresh(self.repo, rel, (self.repo / rel).read_bytes() + b"Moved.\n", DATE, root="anthropic",
                            source=self.W + "zeta-moved")
        self.assertTrue(line.startswith(f"refresh: {rel} "))
        rec = self.manifest("anthropic")[rel]
        self.assertEqual((rec["item"], rec["source"]), (self.ZETA, self.W + "zeta-moved"))
        cp = tool.checker(self.repo, "anthropic")
        self.assertEqual({cp.item_key(r) for r in self.manifest("anthropic").values() if r["class"] == "writing"}, before)


class TestPalantirBlog(Base):
    """A refresh of the palantir blog: a retitled post (one Medium post id at two URLs)."""
    OLD = "https://blog.palantir.com/an-old-title-0123456789ab"
    NEW = "https://blog.palantir.com/a-new-title-0123456789ab"
    REL = "palantir/writing/blog/an-old-title-0123456789ab.md"

    # R20
    def test_a_retitled_post_is_an_alias_of_its_copy_and_is_not_fetched(self):
        self.scratch("palantir")
        self.add_copy("palantir", self.REL, self.OLD, "# An old title\n\nThe body of the post.\n", "blog", "An old title")
        self.seal("palantir")
        self.assertEqual(blog.medium_id(self.NEW), "0123456789ab")
        self.assertIsNone(blog.medium_id("https://blog.palantir.com/tagged/ai"))
        sm = f'<?xml version="1.0"?><urlset><url><loc>{self.NEW}</loc><lastmod>2026-12-01</lastmod></url></urlset>'
        web = Web({blog.SITEMAP: (200, sm), blog.FEED: (200, "<rss><channel/></rss>")})
        out = self.run_all(["--source", "palantir-blog", "--apply"], web)
        self.assertIn("palantir-blog diff: alias 1, unlisted 1", out)
        self.assertIn("palantir-blog apply records: alias 1, state 1", out)
        self.assertFalse(any(self.NEW.rsplit("/", 1)[1] in u for u in web.calls if u != blog.SITEMAP))
        self.assertTrue(out.rstrip().endswith("check: not run (run ap check or GitHub rust)"), out[-1500:])
        man = self.manifest("palantir")
        self.assertEqual(man[self.REL]["aliases"], [self.NEW])
        self.assertNotIn("publisher_state", man[self.REL])  # listed at its alias: not removed
        self.assertEqual(man["palantir/writing/blog/crate-keys.md"]["publisher_state"], "unlisted")
        self.assertFalse((self.repo / "palantir/writing/blog/a-new-title-0123456789ab.md").exists())
        self.assertEqual(self.items("palantir")[self.REL]["aliases"], [self.NEW])
        self.assertFalse((self.repo / "palantir/index/changes.jsonl").exists())
        self.assert_sums()


class TestRedirectFixes(Base):
    """C5: palantir-docs records final URL; H4: two new Anthropic URLs redirecting to one canonical create 1 copy."""

    def test_palantir_docs_redirect_to_copied_url_becomes_alias(self):
        self.scratch("palantir")
        docs_mod = common.load("palantir_docs")
        pp = docs_mod.pages()
        base = "https://www.palantir.com/docs"
        old_u = base + "/foundry/ontology/overview/"
        new_u = base + "/foundry/ontology/old-overview/"
        rel = "palantir/docs/foundry/ontology/overview.md"
        data = (pp.front_matter("Overview", "/foundry/ontology/overview/", COPIED) + "# Overview\n").encode()
        write(self.repo, rel, data)
        man = list(self.manifest("palantir").values())
        man.append({"path": rel, "sha256": sha(data), "class": "documentation", "source": old_u,
                    "copied": COPIED, "title": "Overview", "former": []})
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(man, key=lambda r: r["path"].encode()))
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", [
            {"url": old_u, "section": "foundry/ontology", "title": "Overview", "path": rel}
        ])
        self.seal("palantir")

        def next_html(props):
            return ('<html><body><script id="__NEXT_DATA__" type="application/json">'
                    + json.dumps({"props": {"pageProps": props}}) + "</script></body></html>").encode()

        bar = {"items": [{"type": "pageGroup", "pages": [
            {"link": {"url": "/foundry/ontology/overview/", "text": "Overview"}}]}]}
        side = {"items": [
            {"link": {"url": "/foundry/ontology/overview/", "text": "Overview"}},
            {"link": {"url": "/foundry/ontology/old-overview/", "text": "Old Overview"}},
        ]}
        lp = lambda md, slug: next_html(dict(navBarProps=bar, sidebarNavProps=side, markdown=md,
                                             metadata={"data": {"pageTitle": slug, "slug": slug}}))
        web = Web({
            base + "/foundry/": (200, lp("# Foundry\n", "/foundry/")),
            base + "/apollo/": (200, lp("# Apollo\n", "/apollo/")),
            base + "/gotham/": (200, lp("# Gotham\n", "/gotham/")),
            old_u: (200, lp("# Overview\n", "/foundry/ontology/overview/")),
            new_u: (200, lp("# Overview\n", "/foundry/ontology/overview/"), old_u.rstrip("/")),
        })
        out = self.run_all(["--source", "palantir-docs", "--apply"], web)
        self.assertIn("alias 1", out)
        self.assertEqual(self.manifest("palantir")[rel]["aliases"], [new_u])
        self.assertFalse((self.repo / "palantir/docs/foundry/ontology/old-overview.md").exists())

    def test_anthropic_two_new_redirects_to_one_canonical_create_one_copy_and_two_aliases(self):
        self.scratch("anthropic")
        self.seal("anthropic")
        u1 = "https://www.anthropic.com/news/old-one"
        u2 = "https://www.anthropic.com/news/old-two"
        canon = "https://www.anthropic.com/news/new-canon"
        sm = (f'<?xml version="1.0"?><urlset>'
              f'<url><loc>{u1}</loc><lastmod>2026-12-02</lastmod></url>'
              f'<url><loc>{u2}</loc><lastmod>2026-12-02</lastmod></url></urlset>')
        body = article("Canonical Post", "Body text.")
        web = Web({
            anthropic.SITEMAPS[0]: (200, sm),
            anthropic.SITEMAPS[1]: (200, "<urlset><url><loc>https://claude.com/customers/stub-keep</loc></url></urlset>"),
            anthropic.SITEMAPS[2]: (200, "<urlset><url><loc>https://claude.dev/blog/stub-keep/</loc></url></urlset>"),
            u1: (200, body, canon),
            u2: (200, body, canon),
        })
        self.run_all(["--source", "anthropic", "--apply"], web)
        rel = "anthropic/writing/news/new-canon.md"
        man = self.manifest("anthropic")
        self.assertIn(rel, man)
        self.assertFalse((self.repo / "anthropic/writing/news/new-canon-2.md").exists())
        self.assertEqual(man[rel]["source"], canon)
        self.assertEqual(sorted(man[rel].get("aliases") or []), sorted([u1, u2]))


if __name__ == "__main__":
    unittest.main()
