"""Tests for PR 4 deterministic thin entry maps and find.py --family <id>."""
import importlib.util
import os
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class EntryMapsTest(unittest.TestCase):
    def test_routes_md_size_and_determinism_without_pg(self):
        routes = (ROOT / "ROUTES.md").read_bytes()
        self.assertLessEqual(len(routes), 12288, f"ROUTES.md is {len(routes)} bytes (> 12288)")
        env = dict(os.environ, PGHOST="")
        proc1 = subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / "tools" / "compile_entry_maps.py"), "--check"],
            cwd=str(ROOT), env=env, capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc1.returncode, 0, proc1.stdout + proc1.stderr)
        compiler = _load("compile_entry_maps_test", ROOT / "tools" / "compile_entry_maps.py")
        out1 = compiler.compile_routes_md(root=ROOT)
        out2 = compiler.compile_routes_md(root=ROOT)
        self.assertEqual(out1, out2)
        self.assertEqual(out1.encode("utf-8"), routes)

    def test_check_routes_covers_both_thin_map_and_full_registry(self):
        proc = subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / "check-routes.py")],
            cwd=str(ROOT), capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        m = re.search(r"routes: (\d+) ranges, (\d+) errors", proc.stdout)
        self.assertIsNotNone(m, proc.stdout)
        total_ranges, errors = int(m.group(1)), int(m.group(2))
        self.assertEqual(errors, 0)
        # 272 registry ranges + 18 curated decision-family ranges in thin ROUTES.md
        self.assertGreaterEqual(total_ranges, 270)

        ref = re.compile(
            r"(?:((?:docs/|(?<![\w/.-])(?:palantir|anthropic|github|theory)/)[^\s`:;]+)|(?<![\w/.-])):(\d+)(?:-(\d+))?"
        )
        reg_text = (ROOT / "index" / "routes-registry.md").read_text(encoding="utf-8")
        reg_count = sum(len(list(ref.finditer(line))) for line in reg_text.splitlines())
        self.assertGreaterEqual(reg_count, 270)

    def test_decision_families_registry_valid_and_complete(self):
        compiler = _load("compile_entry_maps_fam", ROOT / "tools" / "compile_entry_maps.py")
        families = compiler.parse_decision_families(
            (ROOT / "index" / "decision-families.yaml").read_text(encoding="utf-8")
        )
        self.assertEqual(len(families), 9)
        ids = {f["id"] for f in families}
        self.assertEqual(ids, {
            "context-governance",
            "lifecycle-stages",
            "spec-driven-development",
            "ontology",
            "anthropic-writing",
            "rust-migration",
            "tailscale-network",
            "child-errors",
            "official-docs",
        })
        thin = (ROOT / "ROUTES.md").read_text(encoding="utf-8")
        for fid in ids:
            self.assertIn(f"`{fid}`", thin)

    def test_find_family_cli_and_unknown_family_error(self):
        find = _load("find_family_test", ROOT / "tools" / "find.py")
        parsed = find.parse(["--family", "ontology"])
        self.assertEqual(parsed[2], "palantir")
        self.assertTrue(len(parsed[0]) >= 3)

        # Explicit --root overrides the family default root
        parsed_override = find.parse(["--family", "ontology", "--root", "docs", "schema"])
        self.assertEqual(parsed_override[2], "docs")
        self.assertEqual(parsed_override[0], [["schema"]])

        with self.assertRaises(find.UsageError):
            find.parse(["--family", "does-not-exist"])
        with self.assertRaises(find.UsageError):
            find.parse(["--family"])

        # Real CLI exit codes: 2 on unknown family, 0 on valid offline family query
        bad = subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / "tools" / "find.py"), "--family", "nope"],
            cwd=str(ROOT), capture_output=True, text=True, check=False,
        )
        self.assertEqual(bad.returncode, 2, bad.stderr)

        good = subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / "tools" / "find.py"), "--family", "ontology", "--max", "3", "--scan"],
            cwd=str(ROOT), capture_output=True, text=True, check=False,
        )
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        self.assertIn("palantir/", good.stdout)

    def test_section_matching_hard_fail_and_fence_skip(self):
        compiler = _load("compile_entry_maps_sec", ROOT / "tools" / "compile_entry_maps.py")
        # Exact match wins over earlier prefix match
        sections = {"Rust migration": 10, "Rust": 42}
        self.assertEqual(compiler._find_section_line(sections, "Rust"), 42)
        self.assertEqual(compiler._find_section_line(sections, "Rust mig"), 10)
        self.assertIsNone(compiler._find_section_line(sections, "Missing"))

        # Comments inside fenced code blocks must not be treated as headings
        reg = "## Real Heading\n```bash\n# Fake Heading\n```\n"
        _, parsed_sec = compiler._extract_registry_stats(reg)
        self.assertIn("Real Heading", parsed_sec)
        self.assertNotIn("Fake Heading", parsed_sec)

        # Missing registry section fails hard during compile_routes_md
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            (tmp / "index").mkdir()
            (tmp / "index" / "routes-registry.md").write_text("## Other\n", encoding="utf-8")
            (tmp / "index" / "decision-families.yaml").write_text(
                (ROOT / "index" / "decision-families.yaml").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                compiler.compile_routes_md(root=tmp)

    def test_find_rejects_invalid_family_root(self):
        import tempfile
        find = _load("find_root_val_test", ROOT / "tools" / "find.py")
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            (tmp / "index").mkdir()
            (tmp / "index" / "decision-families.yaml").write_text(
                "families:\n"
                "  - id: bad-root\n"
                "    title: Bad\n"
                "    root: bogus\n"
                "    seed_query: test\n",
                encoding="utf-8",
            )
            with self.assertRaises(find.UsageError):
                find._load_decision_families(tmp)


if __name__ == "__main__":
    unittest.main()
