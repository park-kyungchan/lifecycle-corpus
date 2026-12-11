"""ci/check_transcripts.py on scratch trees: one test for each requirement (specs/youtube.md R16 to R18).

Each test writes invented transcripts (made-up words, never text of the channels) under a scratch root and
runs the checker there, as the repository's check runs it.
"""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = ("title", "channel", "video_id", "url", "upload_date", "duration", "captions", "track", "fetched", "text")
RECIPE = ("prompt_version", "fps", "resolution", "chunk_seconds", "covered_seconds")
MULTI_TEXT = "multimodal audio and visual slides transcribed via Vertex AI Gemini"
CAPTION_TEXT = "original captions, converted from WebVTT; not edited"
WORDS = "alpha bravo charlie delta echo foxtrot golf hotel india juliet kilo lima mike november oscar papa".split()


def stamp(t):
    return f"[{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}]" if t >= 3600 else f"[{t // 60:02d}:{t % 60:02d}]"


def sentence(n):
    """A sentence of about 90 characters that differs for each n (and shares no 200-character run with another)."""
    return " ".join(WORDS[(n * 7 + k * 3 + n // 16) % 16] + str(n * 31 + k) for k in range(10)) + "."


def make(duration=1500, covered=None, stamps=None, visuals=None, vid="aaaaaaaaaaa", captions="gemini-vertex",
         recipe=True, extra="", dur_text=None):
    """A transcript text: paragraphs every 30 s to the duration, a visual block every 5 minutes."""
    covered = duration if covered is None else covered
    stamps = list(range(0, duration + 1, 30)) if stamps is None else stamps
    visuals = list(range(0, duration, 300)) if visuals is None else visuals
    fm = {"title": "Invented", "channel": "Cloud X Berry", "video_id": vid,
          "url": "https://www.youtube.com/watch?v=" + vid, "upload_date": "2026-12-05",
          "duration": dur_text or f"{duration // 60}:{duration % 60:02d}", "captions": captions, "track": "en",
          "fetched": "2026-12-08 (ap-yt-transcribe gemini-3-flash-preview)",
          "text": MULTI_TEXT if captions == "gemini-vertex" else CAPTION_TEXT}
    if recipe:
        fm.update({"prompt_version": "v1", "fps": "1", "resolution": "low", "chunk_seconds": "300",
                   "covered_seconds": str(covered)})
    head = "---\n" + "".join(f"{k}: {json.dumps(v)}\n" for k, v in fm.items()) + "---\n"
    body = ["# Invented", "", "## Transcript (Audio + Visual Slides)", ""]
    for n, t in enumerate(stamps):
        body += [f"{stamp(t)} {sentence(n)}", ""]
    for n, t in enumerate(visuals):
        body += [f"[VISUAL @ {stamp(t)[1:-1]}]", f"Slide: {sentence(1000 + n)}", ""]
    return head + "\n".join(body) + extra


class CheckTranscripts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)

    def put(self, text, vid="aaaaaaaaaaa", folder="cloudxberry"):
        p = self.root / "youtube" / folder / f"2026-12-05-{vid}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p.relative_to(self.root).as_posix()

    def run_check(self, *args):
        r = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "ci/check_transcripts.py"), str(self.root), *args],
                           capture_output=True, text=True)
        return r.returncode, r.stdout.strip().splitlines(), r.stderr

    def assertFails(self, text, check):
        rel = self.put(text)
        code, lines, _ = self.run_check()
        self.assertEqual(code, 1, lines)
        self.assertIn(f"{rel} {check}", lines)
        self.assertEqual(lines[-1], "transcripts: 1 files, 0 captions, 0 legacy, 1 multimodal, 1 failing")

    def test_a_good_multimodal_transcript_passes(self):
        self.put(make())
        self.assertEqual(self.run_check()[:2], (0, ["transcripts: 1 files, 0 captions, 0 legacy, 1 multimodal, 0 failing"]))

    def test_captions_and_legacy_are_counted_and_not_failed(self):
        self.put(make(captions="youtube-automatic", recipe=False, stamps=[300, 10], visuals=[]), vid="bbbbbbbbbbb")
        self.put(make(captions="uploader", recipe=False), vid="ccccccccccc")
        self.put(make(recipe=False, stamps=[500, 0], covered=0, visuals=[]), vid="ddddddddddd")
        self.assertEqual(self.run_check()[:2], (0, ["transcripts: 3 files, 2 captions, 1 legacy, 0 multimodal, 0 failing"]))

    def test_timestamps_that_fall_fail(self):
        stamps = list(range(0, 1501, 30))
        stamps[10], stamps[11] = stamps[11], stamps[10]
        self.assertFails(make(stamps=stamps), "timestamps")

    def test_a_covered_part_under_95_percent_fails(self):
        self.assertFails(make(covered=1424), "covered")
        self.put(make(covered=1425))
        self.assertEqual(self.run_check()[0], 0)

    def test_a_last_timestamp_more_than_5_percent_off_fails_before_and_after(self):
        self.assertFails(make(stamps=list(range(0, 1424, 30))), "last_timestamp")
        self.assertFails(make(stamps=list(range(0, 1576, 30)) + [1576]), "last_timestamp")
        self.put(make(stamps=list(range(0, 1420, 30)) + [1425]))
        self.assertEqual(self.run_check()[0], 0)
        self.put(make(stamps=list(range(0, 1500, 30)) + [1575]))
        self.assertEqual(self.run_check()[0], 0)

    def test_an_unknown_duration_skips_covered_and_last_timestamp(self):
        self.put(make(dur_text="unknown", covered=1, stamps=[0, 30, 4000], visuals=list(range(0, 4000, 500))))
        self.assertEqual(self.run_check()[:2], (0, ["transcripts: 1 files, 0 captions, 0 legacy, 1 multimodal, 0 failing"]))

    def test_a_passage_that_repeats_more_than_twice_fails(self):
        loop = "\n\n" + "\n\n".join(sentence(5000 + n) for n in range(3))
        self.assertFails(make(extra=loop * 3), "repeat")
        self.put(make(extra=loop * 2))
        self.assertEqual(self.run_check()[0], 0)

    def test_ten_minutes_without_a_visual_block_fail(self):
        self.assertFails(make(visuals=[0, 300, 1200]), "visual")
        self.assertFails(make(visuals=[]), "visual")
        self.assertFails(make(visuals=[0, 300, 600]), "visual")
        self.put(make(visuals=[0, 600, 1200]))
        self.assertEqual(self.run_check()[0], 0)

    def test_hour_stamps_are_read(self):
        n = 7200
        self.put(make(duration=n, stamps=list(range(0, n + 1, 60)), visuals=list(range(0, n, 300))))
        self.assertEqual(self.run_check()[0], 0)
        self.assertFails(make(duration=n, stamps=list(range(0, n - 360, 60)), visuals=list(range(0, n, 300))), "last_timestamp")

    def test_json_prints_the_same_as_one_object(self):
        rel = self.put(make(covered=10))
        self.put(make(captions="uploader", recipe=False), vid="bbbbbbbbbbb")
        code, lines, _ = self.run_check("--json")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads("\n".join(lines)), {
            "files": 2, "captions": 1, "legacy": 0, "multimodal": 1, "failing": 1,
            "failures": [{"path": rel, "check": "covered"}]})

    def test_an_unreadable_front_matter_fails_and_other_files_are_not_read(self):
        rel = self.put("---\ntitle: \"x\"\n---\n")
        (self.root / "youtube" / "cloudxberry" / "notes.txt").write_text("x", encoding="utf-8")
        (self.root / "youtube" / "README.md").write_text("x", encoding="utf-8")
        code, lines, _ = self.run_check()
        self.assertEqual(code, 1)
        self.assertEqual(lines, [f"{rel} front_matter", "transcripts: 1 files, 0 captions, 0 legacy, 0 multimodal, 1 failing"])

    def test_no_youtube_folder_is_zero_files(self):
        self.assertEqual(self.run_check()[:2], (0, ["transcripts: 0 files, 0 captions, 0 legacy, 0 multimodal, 0 failing"]))

    def test_the_checker_imports_only_the_standard_library_and_opens_no_socket(self):
        text = (ROOT / "ci/check_transcripts.py").read_text(encoding="utf-8")
        imported = {l.split()[1].split(".")[0] for l in text.splitlines() if l.startswith(("import ", "from "))}
        self.assertLessEqual(imported, set(sys.stdlib_module_names))
        for word in ("socket", "urllib", "http", "subprocess"):
            self.assertNotIn(word, imported)


if __name__ == "__main__":
    unittest.main()
