"""Regression fixtures locking exact overlap-merge additive RRF semantics (tools/find.py).

Round 4 contract lock MF-05:
1. Overlapping lex [10,20] + sem [15,25] adds RRF contribution and keeps existing span [10,20].
2. Adjacent non-overlapping lex [10,20] + sem [21,30] stays two separate hits.
3. Second overlapping sem chunk updates sem_score = max(...) without double-adding RRF.
4. Non-overlapping sem hit appends with lex_rank = None.
"""
import hashlib
import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_find():
    spec = importlib.util.spec_from_file_location("find_rrf_merge_mod", ROOT / "tools" / "find.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class FindRrfMergeTest(unittest.TestCase):
    def setUp(self):
        self.find = _load_find()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        rel = "docs/sample.md"
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        lines = [f"line {i:02d} alpha beta gamma" for i in range(1, 51)]
        data = ("\n".join(lines) + "\n").encode("utf-8")
        p.write_bytes(data)
        self.rel = rel
        self.sha = hashlib.sha256(data).hexdigest()

    def _run_rrf(self, lex_hits, sem_rows):
        original_collect = self.find._collect_hybrid_lexical

        class _VB(self.find.VectorBackend):
            def search(self, query_vec, root_name, top_k=20):
                return list(sem_rows)[:top_k]

        try:
            self.find._collect_hybrid_lexical = lambda *a, **kw: ([dict(h) for h in lex_hits], 1)
            code, out = self.find.find_hybrid(
                self.root,
                [["alpha"]],
                cap=10,
                root_name="docs",
                embed_fn=lambda _q: [1.0, 0.0],
                backend=_VB(),
                state=self.find.release_state(),
                fts_db=None,
            )
            return code, out
        finally:
            self.find._collect_hybrid_lexical = original_collect

    def _lex(self, a1, b1):
        # find.py stores 0-indexed inclusive lines in a, b
        return {
            "rel": self.rel,
            "a": a1 - 1,
            "b": b1 - 1,
            "i": a1 - 1,
            "on_line": 1,
            "title": 0,
            "head": 0,
            "density": 0.5,
            "cls": "docs",
            "date": "-",
            "count": 50,
            "source": None,
            "path": "Sample",
            "line": "line alpha",
        }

    def _sem(self, s1, e1):
        return {
            "path": self.rel,
            "root": "docs",
            "start_line": s1,
            "end_line": e1,
            "sha256": self.sha,
            "heading": "Sample",
            "preview": "line alpha",
        }

    def _hit_ranges(self, out):
        ranges = []
        for line in out.splitlines():
            if line.startswith(self.rel + ":"):
                span = line.split(" ", 1)[0].split(":", 1)[1]
                a, b = span.split("-")
                ranges.append((int(a), int(b)))
        return ranges

    def test_1_overlapping_lex_and_sem_merge_keeps_existing_span_and_sums_rrf(self):
        # lex [10,20] + sem [15,25] overlap -> 1 merged hit keeping [10,20]
        # non-overlapping lex [35,38] has same lex rank if separate, so test ordering via second lex hit
        code, out = self._run_rrf(
            [self._lex(10, 20), self._lex(35, 40)],
            [(0.90, self._sem(15, 25))],
        )
        self.assertEqual(code, 0, out)
        self.assertIn("2 hybrid hits (2 lexical, 1 semantic)", out)
        self.assertEqual(self._hit_ranges(out), [(10, 20), (35, 40)])

    def test_2_adjacent_non_overlapping_ranges_stay_two_hits(self):
        # lex [10,20] and sem [21,30] are adjacent (20 < 21), NOT overlapping -> 2 hits.
        # Both tie on RRF=1/61; sem_score 0.95 beats lex-only (-1.0) on tiebreak.
        code, out = self._run_rrf(
            [self._lex(10, 20)],
            [(0.95, self._sem(21, 30))],
        )
        self.assertEqual(code, 0, out)
        self.assertIn("2 hybrid hits (1 lexical, 1 semantic)", out)
        self.assertEqual(self._hit_ranges(out), [(21, 30), (10, 20)])

    def test_3_second_overlapping_sem_does_not_double_add_rrf(self):
        # lex1 [10,20] gets sem rank 1 (score 0.50) AND overlapping sem rank 2 (score 0.99).
        # lex2 [35,40] gets sem rank 3 (score 0.40).
        # Wait: verify second overlap doesn't add 1/(60+2) on top of 1/(60+1) by pitting
        # lex2 [35,40] (lex rank 2 + sem rank 1) against lex1 [10,20] (lex rank 1 + sem rank 2 + sem rank 3).
        # With additive RRF:
        #   lex1 = 1/61 + 1/62 = 0.032522 (if double-added: +1/63 = 0.048395!)
        #   lex2 = 1/62 + 1/61 = 0.032522 (tie broken by sem_score!)
        # Wait: if lex1 had double-added RRF it would beat lex2 EVEN if lex2 has higher sem_score (0.99 vs 0.80)!
        code, out = self._run_rrf(
            [self._lex(10, 20), self._lex(35, 40)],
            [
                (0.99, self._sem(35, 40)),  # sem rank 1 -> lex2
                (0.50, self._sem(12, 18)),  # sem rank 2 -> lex1 (first overlap)
                (0.80, self._sem(14, 19)),  # sem rank 3 -> lex1 (second overlap: max score 0.80, NO RRF add)
            ],
        )
        self.assertEqual(code, 0, out)
        # lex1 and lex2 tie on RRF (1/61 + 1/62); lex2 wins tiebreak because max sem_score 0.99 > 0.80!
        # If rank 3 had been double-added, lex1 would wrongly jump ahead.
        self.assertEqual(self._hit_ranges(out), [(35, 40), (10, 20)])

        # Discriminating max(sem_score) update check: lex1 gets rank 2 (0.50) then rank 3 (0.95),
        # while lex2 gets rank 1 (0.70). Tie on RRF (1/61 + 1/62); lex1 wins ONLY if sem_score updates to 0.95!
        code2, out2 = self._run_rrf(
            [self._lex(10, 20), self._lex(35, 40)],
            [
                (0.70, self._sem(35, 40)),  # sem rank 1 -> lex2
                (0.50, self._sem(12, 18)),  # sem rank 2 -> lex1 (first overlap)
                (0.95, self._sem(14, 19)),  # sem rank 3 -> lex1 (second overlap: updates max score to 0.95)
            ],
        )
        self.assertEqual(code2, 0, out2)
        self.assertEqual(self._hit_ranges(out2), [(10, 20), (35, 40)])

    def test_4_non_overlapping_sem_appends_separately(self):
        code, out = self._run_rrf(
            [self._lex(10, 20)],
            [(0.88, self._sem(30, 35))],
        )
        self.assertEqual(code, 0, out)
        self.assertIn("2 hybrid hits (1 lexical, 1 semantic)", out)
        self.assertEqual(self._hit_ranges(out), [(30, 35), (10, 20)])


if __name__ == "__main__":
    unittest.main()
