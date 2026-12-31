"""ci/check_youtube.py and tools/youtube_build.py on scratch trees: one test for each requirement.

Each test copies the two programs into a scratch tree, writes invented yt-dlp downloads (info.json
and WebVTT files of made-up videos, never text of the channels) and runs the tool and the check there.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTO = "auto"


def info(vid, channel="Cloud X Berry", date="20260801", title=None, duration=95, **extra):
    d = {"_type": "video", "id": vid, "title": title or f"Invented video {vid}", "channel": channel,
         "upload_date": date, "duration": duration, "epoch": 1796485402, "live_status": "not_live",
         "was_live": False, "subtitles": {}, "automatic_captions": {"en": [], "en-orig": []},
         "_version": {"version": "2099.01.01"}}
    d.update(extra)
    return d


def rolling(words_by_line, step=4.0):
    """An automatic-caption WebVTT: each line arrives with word tags, then rolls up beside the next."""
    out, prev, t = ["WEBVTT", "Kind: captions", "Language: en", ""], "", 0.0
    for line in words_by_line:
        words = line.split()
        tagged = words[0] + "".join(f"<00:00:0{i}.000><c> {w}</c>" for i, w in enumerate(words[1:], 1))
        out += [f"{hms(t)} --> {hms(t + step - 0.01)} align:start position:0%", prev or " ", tagged, ""]
        out += [f"{hms(t + step - 0.01)} --> {hms(t + step)} align:start position:0%", line, " ", ""]
        prev, t = line, t + step
    return "\n".join(out) + "\n"


def plain(cues):
    """An uploader WebVTT from (start seconds, text) cues."""
    out = ["WEBVTT", ""]
    for n, (t, text) in enumerate(cues, 1):
        out += [str(n), f"{hms(t)} --> {hms(t + 2)}", text, ""]
    return "\n".join(out)


def hms(t):
    h, m, s = int(t) // 3600, int(t) % 3600 // 60, t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name) / "corpus"
        self.dl = pathlib.Path(tmp.name) / "dl"
        self.dl.mkdir()
        for rel in ("ci/check_youtube.py", "tools/youtube_build.py"):
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, self.root / rel)
        self.de16 = pathlib.Path(tmp.name) / "de16.txt"
        self.de16.write_text("https://www.youtube.com/watch?v=oldKept0001\n", encoding="utf-8")
        self.video(info("newCxb00001", date="20260901"), en_orig=rolling(["first line here", "second line here"]))
        self.video(info("oldKept0001", date="20260212"), en_orig=rolling(["kept by its id"]))
        self.video(info("newAie00001", channel="AI Engineer", date="20261010",
                        subtitles={"en": []}), en=plain([(0, "Hello &amp; welcome."), (3, "Second cue.")]))
        self.video(info("noCaps00001", channel="AI Engineer", date="20260701", duration=None))

    def video(self, meta, en_orig=None, en=None, others=None, where=None):
        where = where or self.dl
        (where / f"{meta['id']}.info.json").write_text(json.dumps(meta), encoding="utf-8")
        for lang, text in (("en-orig", en_orig), ("en", en), *(others or {}).items()):
            if text is not None:
                (where / f"{meta['id']}.{lang}.vtt").write_text(text, encoding="utf-8")

    def build(self, *dirs):
        r = subprocess.run([sys.executable, "-I", "-B", "tools/youtube_build.py", *(str(d) for d in dirs or [self.dl]),
                            "--de16", str(self.de16)], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout.splitlines()

    def run_check(self):
        r = subprocess.run([sys.executable, "-I", "-B", "ci/check_youtube.py"], cwd=self.root,
                           capture_output=True, text=True)
        return r.returncode, r.stdout.strip().splitlines()

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def files(self):
        return sorted(p.relative_to(self.root).as_posix() for p in (self.root / "youtube").rglob("*") if p.is_file())


class BuildTest(Base):
    def test_build_writes_transcripts_indexes_and_readme(self):
        self.build()
        self.assertEqual(self.files(), [
            "youtube/README.md",
            "youtube/aidotengineer/2026-10-10-newAie00001.md",
            "youtube/aidotengineer/INDEX.md",
            "youtube/cloudxberry/2026-02-12-oldKept0001.md",
            "youtube/cloudxberry/2026-09-01-newCxb00001.md",
            "youtube/cloudxberry/INDEX.md",
        ])
        text = self.read("youtube/cloudxberry/2026-09-01-newCxb00001.md")
        self.assertEqual(text.split("\n")[:13], [
            "---",
            'title: "Invented video newCxb00001"',
            'channel: "Cloud X Berry"',
            'video_id: "newCxb00001"',
            'url: "https://www.youtube.com/watch?v=newCxb00001"',
            'upload_date: "2026-09-01"',
            'duration: "1:35"',
            'captions: "youtube-automatic"',
            'track: "en-orig"',
            'fetched: "2026-12-05 (yt-dlp 2099.01.01)"',
            'text: "original captions, converted from WebVTT; not edited"',
            "---",
            "# Invented video newCxb00001",
        ])
        self.assertIn("[00:00] first line here second line here\n", text)
        index = self.read("youtube/aidotengineer/INDEX.md")
        self.assertTrue(index.startswith("Rendered by "))
        rows = [l for l in index.splitlines() if l.startswith("| 2026")]
        self.assertEqual(rows, [
            "| 2026-10-10 | Invented video newAie00001 | 1:35 | [2026-10-10-newAie00001.md](2026-10-10-newAie00001.md) |",
            "| 2026-07-01 | Invented video noCaps00001 | unknown | no English captions (noCaps00001) |",
        ])
        self.assertIn("- \x60oldKept0001\x60 2026-02-12 Invented video oldKept0001", self.read("youtube/README.md"))
        self.assertEqual(self.run_check(), (0, ["youtube: 6 files, 0 errors"]))

    def test_scope_rule(self):
        for meta in (info("tooOld00001", date="20260604"),
                     info("wasLive0001", live_status="was_live"),
                     info("wasLive0002", was_live=True, live_status=None),
                     info("liveTitle01", title="Friday LIVESTREAM: questions"),
                     info("otherChan01", channel="Somebody Else")):
            self.video(meta, en_orig=rolling(["words"]))
        (self.dl / "UCplaylist00.info.json").write_text(json.dumps({"_type": "playlist", "id": "UCplaylist00",
                                                                   "channel": "Cloud X Berry"}), encoding="utf-8")
        self.build()
        names = " ".join(self.files()) + self.read("youtube/cloudxberry/INDEX.md")
        for vid in ("tooOld00001", "wasLive0001", "wasLive0002", "liveTitle01", "otherChan01", "UCplaylist00"):
            self.assertNotIn(vid, names)
        self.assertIn("2026-02-12-oldKept0001.md", names)

    def test_track_preference_and_caption_kind(self):
        self.video(info("bothTrack01"), en_orig=rolling(["from en orig"]), en=rolling(["from en"]))
        self.video(info("enOnly00001", subtitles={"en": []}), en=plain([(0, "uploader words")]))
        self.video(info("enUsOnly001", automatic_captions={}), others={"en-US": plain([(0, "regional words")]),
                                                                       "en-GB": plain([(0, "other words")])})
        self.build()
        both = self.read("youtube/cloudxberry/2026-08-01-bothTrack01.md")
        self.assertIn('track: "en-orig"', both)
        self.assertIn("from en orig", both)
        only = self.read("youtube/cloudxberry/2026-08-01-enOnly00001.md")
        self.assertIn('track: "en"', only)
        self.assertIn('captions: "uploader"', only)
        us = self.read("youtube/cloudxberry/2026-08-01-enUsOnly001.md")
        self.assertIn('track: "en-GB"', us)
        self.assertIn('captions: "uploader"', us)

    def test_conversion_removes_rolling_repeats_unescapes_and_stamps(self):
        lines = [f"line {n} of the talk" for n in range(30)]
        self.video(info("longTalk001", duration=3700), en_orig=rolling(lines, step=4.0))
        self.video(info("hourMark001"), en=plain([(5, "Tom &amp; Jerry &lt;b&gt;"), (3605, "after an hour")]))
        self.build()
        text = self.read("youtube/cloudxberry/2026-08-01-longTalk001.md")
        body = text.split("---\n", 2)[2]
        for n in range(30):
            self.assertEqual(body.count(f"line {n} of the talk"), 1, n)
        stamps = [p.split("]")[0] + "]" for p in body.split("\n\n")[1:]]
        self.assertEqual(stamps, ["[00:00]", "[00:32]", "[01:04]", "[01:36]"])
        hour = self.read("youtube/cloudxberry/2026-08-01-hourMark001.md")
        self.assertIn("[00:05] Tom & Jerry <b>\n\n[1:00:05] after an hour\n", hour)

    def test_rewrites_only_changed_files(self):
        self.build()
        before = {p: (self.root / p).stat().st_mtime_ns for p in self.files()}
        out = self.build()
        self.assertEqual(out[-1], "youtube: 0 written, 6 unchanged, 0 removed")
        self.assertEqual(before, {p: (self.root / p).stat().st_mtime_ns for p in self.files()})

    def test_genuine_repeated_speech_preserved_while_rolling_overlap_collapsed(self):
        # Plain uploader VTT with a clear pause (>0.5s) repeating the exact phrase must preserve both cues.
        self.video(
            info("repeatSp001", subtitles={"en": []}),
            en=plain([(0.0, "Never skip validation."), (4.0, "Never skip validation."), (8.0, "Check the hash.")]),
        )
        # Rolling auto-captions (touching timestamps + <c> tags) must still collapse overlaps.
        self.video(
            info("rollOver001"),
            en_orig=rolling(["alpha beta", "gamma delta"]),
        )
        self.build()
        rep = self.read("youtube/cloudxberry/2026-08-01-repeatSp001.md")
        self.assertEqual(rep.count("Never skip validation."), 2)
        self.assertIn("Check the hash.", rep)
        rol = self.read("youtube/cloudxberry/2026-08-01-rollOver001.md")
        self.assertEqual(rol.count("alpha beta"), 1)
        self.assertEqual(rol.count("gamma delta"), 1)
        readme = self.read("youtube/README.md")
        self.assertIn("gemini-vertex", readme)
        self.assertIn("youtube-automatic", readme)

    def test_a_later_dir_adds_captions_and_a_video_no_longer_kept_is_removed(self):
        self.build()
        later = self.dl.parent / "dl2"
        later.mkdir()
        self.video(info("noCaps00001", channel="AI Engineer", date="20260701"), en_orig=rolling(["now captioned"]),
                   where=later)
        self.de16.write_text("", encoding="utf-8")
        out = self.build(self.dl, later)
        self.assertIn("removed youtube/cloudxberry/2026-02-12-oldKept0001.md", out)
        self.assertIn("youtube/aidotengineer/2026-07-01-noCaps00001.md", self.files())
        self.assertIn("| 2026-07-01 | Invented video noCaps00001 | 1:35 |", self.read("youtube/aidotengineer/INDEX.md"))
        self.assertEqual(self.run_check()[0], 0)

    def test_a_transcript_whose_captions_are_not_given_is_kept(self):
        self.build()
        (self.dl / "newCxb00001.en-orig.vtt").unlink()
        out = self.build()
        self.assertIn("youtube/cloudxberry/2026-09-01-newCxb00001.md", self.files())
        self.assertIn("kept youtube/cloudxberry/2026-09-01-newCxb00001.md (no captions in the given dirs)", out)
        self.assertEqual(self.run_check()[0], 0)

    def test_the_tool_and_the_check_import_only_the_standard_library(self):
        for rel in ("tools/youtube_build.py", "ci/check_youtube.py", "ci/check_transcripts.py"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            imported = {l.split()[1].split(".")[0] for l in text.splitlines() if l.startswith(("import ", "from "))}
            self.assertLessEqual(imported, set(sys.stdlib_module_names), rel)
            self.assertNotIn("urllib", text)
            self.assertNotIn("cookie", text.lower())

    def test_preserves_gemini_vertex_transcript_when_vtt_exists(self):
        self.build()
        rel = "youtube/cloudxberry/2026-09-01-newCxb00001.md"
        text = self.read(rel)
        multi = text.replace('captions: "youtube-automatic"', 'captions: "gemini-vertex"').replace(
            'text: "original captions, converted from WebVTT; not edited"',
            'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"',
        ).replace(
            'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"\n',
            'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"\n'
            'prompt_version: "v1"\nfps: "1"\nresolution: "low"\nchunk_seconds: "300"\ncovered_seconds: "95"\n',
        ) + "\n[VISUAL @ 00:10] Slide heading\n"
        (self.root / rel).write_text(multi, encoding="utf-8")
        out = self.build()
        self.assertEqual(self.read(rel), multi)
        self.assertTrue(any("multimodal" in l and "newCxb00001" in l for l in out), out)
        self.assertEqual(self.run_check()[0], 0)

    def test_optional_de16_preserves_readme_kept_lines_and_captionless_rows(self):
        self.build()
        readme_before = self.read("youtube/README.md")
        self.assertIn("3 allowlisted YouTube channels", readme_before)
        self.assertIn("`palantirdev/` (no transcripts yet)", readme_before)
        self.assertIn("- `oldKept0001` 2026-02-12 Invented video oldKept0001", readme_before)
        empty = self.root.parent / "empty-dl"
        empty.mkdir()
        r = subprocess.run([sys.executable, "-I", "-B", "tools/youtube_build.py", str(empty)],
                           cwd=self.root, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("- `oldKept0001` 2026-02-12 Invented video oldKept0001", self.read("youtube/README.md"))
        self.assertIn("no English captions (noCaps00001)", self.read("youtube/aidotengineer/INDEX.md"))
        self.assertEqual(self.run_check()[0], 0)

    def test_adversary_p5_fixes(self):
        self.build()
        # Out-of-scope gemini-vertex transcript (removed from kept) is pruned cleanly so check passes.
        rel = "youtube/cloudxberry/2026-02-12-oldKept0001.md"
        multi = self.read(rel).replace('captions: "youtube-automatic"', 'captions: "gemini-vertex"').replace(
            'text: "original captions, converted from WebVTT; not edited"',
            'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"',
        )
        (self.root / rel).write_text(multi, encoding="utf-8")
        self.de16.write_text("", encoding="utf-8")
        out = self.build()
        self.assertFalse((self.root / rel).exists())
        self.assertIn(f"removed {rel}", out)
        self.assertEqual(self.run_check()[0], 0)
        # Empty reserved palantirdev/ directory does not emit INDEX.md or break '(no transcripts yet)'.
        (self.root / "youtube/palantirdev").mkdir(exist_ok=True)
        self.build()
        self.assertFalse((self.root / "youtube/palantirdev/INDEX.md").exists())
        self.assertIn("`palantirdev/` (no transcripts yet)", self.read("youtube/README.md"))
        # Unparseable gemini-vertex transcript fails loudly instead of being deleted silently.
        bad = self.root / "youtube/cloudxberry/2026-09-02-badMulti001.md"
        bad.write_text('---\ncaptions: "gemini-vertex"\n---\n# Bad\n', encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", "-B", "tools/youtube_build.py", str(self.dl), "--de16", str(self.de16)],
                           cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertTrue(bad.exists())

    def test_multimodal_out_of_scope_date_not_preserved_when_upload_date_enters_scope(self):
        for with_vtt in (True, False):
            with self.subTest(with_vtt=with_vtt):
                self.setUp()
                self.build()
                old_rel = "youtube/cloudxberry/2026-02-12-oldKept0001.md"
                multi = self.read(old_rel).replace('captions: "youtube-automatic"', 'captions: "gemini-vertex"').replace(
                    'text: "original captions, converted from WebVTT; not edited"',
                    'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"',
                ).replace(
                    'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"\n',
                    'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"\n'
                    'prompt_version: "v1"\nfps: "1"\nresolution: "low"\nchunk_seconds: "300"\ncovered_seconds: "95"\n',
                )
                (self.root / old_rel).write_text(multi, encoding="utf-8")
                self.de16.write_text("", encoding="utf-8")
                info_path = self.dl / "oldKept0001.info.json"
                data = json.loads(info_path.read_text(encoding="utf-8"))
                data["upload_date"] = "20260901"
                info_path.write_text(json.dumps(data), encoding="utf-8")
                if not with_vtt:
                    for p in self.dl.glob("oldKept0001.*.vtt"):
                        p.unlink()
                out = self.build()
                self.assertFalse((self.root / old_rel).exists(), out)
                if with_vtt:
                    self.assertTrue((self.root / "youtube/cloudxberry/2026-09-01-oldKept0001.md").is_file(), out)
                code, chk = self.run_check()
                self.assertEqual(code, 0, chk)

    def test_rejected_channel_metadata_prunes_existing_transcript_while_absent_keeps(self):
        self.build()
        rel = "youtube/cloudxberry/2026-09-01-newCxb00001.md"
        kept_rel = "youtube/cloudxberry/2026-02-12-oldKept0001.md"
        self.assertTrue((self.root / rel).is_file())
        self.assertTrue((self.root / kept_rel).is_file())
        # Reject newCxb00001 by moving its metadata channel outside the allowlist.
        info_path = self.dl / "newCxb00001.info.json"
        data = json.loads(info_path.read_text(encoding="utf-8"))
        data["channel"] = "Unlisted Channel"
        info_path.write_text(json.dumps(data), encoding="utf-8")
        # Remove oldKept0001 metadata completely (absent -> must still be kept).
        (self.dl / "oldKept0001.info.json").unlink()
        out = self.build()
        self.assertFalse((self.root / rel).exists(), out)
        self.assertIn(f"removed {rel}", out)
        self.assertTrue((self.root / kept_rel).is_file(), out)
        code, chk = self.run_check()
        self.assertEqual(code, 0, chk)

    def test_unparseable_gemini_vertex_forms_fail_loudly_and_preserve_file(self):
        cases = (
            ("unquoted", "captions: gemini-vertex", True),
            ("unquoted", "captions: gemini-vertex", False),
            ("single_quoted", "captions: 'gemini-vertex'", True),
            ("single_quoted", "captions: 'gemini-vertex'", False),
        )
        for label, line, with_vtt in cases:
            with self.subTest(label=label, with_vtt=with_vtt):
                self.setUp()
                self.build()
                if with_vtt:
                    rel = "youtube/cloudxberry/2026-09-01-newCxb00001.md"
                else:
                    rel = "youtube/cloudxberry/2026-09-02-badMulti001.md"
                bad_text = f"---\n{line}\n---\n# Bad {label}\n"
                bad_path = self.root / rel
                bad_path.write_text(bad_text, encoding="utf-8")
                r = subprocess.run(
                    [sys.executable, "-I", "-B", "tools/youtube_build.py", str(self.dl), "--de16", str(self.de16)],
                    cwd=self.root, capture_output=True, text=True,
                )
                self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("unparseable multimodal transcript", r.stderr)
                self.assertEqual(bad_path.read_text(encoding="utf-8"), bad_text)


class CheckTest(Base):
    def setUp(self):
        super().setUp()
        self.build()

    def assertRefused(self, refusal):
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn(refusal, out)
        self.assertRegex(out[-1], r"^youtube: [0-9]+ files, [1-9][0-9]* errors$")

    def put(self, rel, text):
        (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.root / rel).write_text(text, encoding="utf-8")

    def test_no_root(self):
        shutil.rmtree(self.root / "youtube")
        self.assertEqual(self.run_check(), (0, ["youtube: no root"]))

    def test_file_unexpected(self):
        self.put("youtube/cloudxberry/notes.txt", "x\n")
        self.put("youtube/elsewhere/2026-09-01-newCxb00001.md", "x\n")
        self.assertRefused("file_unexpected@youtube/cloudxberry/notes.txt")
        self.assertRefused("file_unexpected@youtube/elsewhere/2026-09-01-newCxb00001.md")

    def test_front_matter_invalid(self):
        rel = "youtube/cloudxberry/2026-09-01-newCxb00001.md"
        for old, new in (('captions: "youtube-automatic"', 'captions: "edited by hand"'),
                         ('track: "en-orig"\n', ''),
                         ('channel: "Cloud X Berry"', 'channel: "AI Engineer"')):
            good = self.read(rel)
            self.put(rel, good.replace(old, new))
            self.assertRefused(f"front_matter_invalid@{rel}")
            self.put(rel, good)

    def test_front_matter_recipe_members(self):
        rel = "youtube/cloudxberry/2026-09-01-newCxb00001.md"
        good = self.read(rel)
        multi = good.replace('captions: "youtube-automatic"', 'captions: "gemini-vertex"').replace(
            'text: "original captions, converted from WebVTT; not edited"',
            'text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"')
        recipe = ('prompt_version: "v1"\nfps: "1"\nresolution: "low"\nchunk_seconds: "300"\n'
                  'covered_seconds: "95"\n')
        end = "text: \"multimodal audio and visual slides transcribed via Vertex AI Gemini\"\n"
        admitted = multi.replace(end, end + recipe)
        self.put(rel, admitted)
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        # the check admits no other set of members, order or kind of transcript
        refused = {
            "four of five": admitted.replace('covered_seconds: "95"\n', ""),
            "out of order": admitted.replace('fps: "1"\nresolution: "low"\n', 'resolution: "low"\nfps: "1"\n'),
            "not a string": admitted.replace('fps: "1"', "fps: 1"),
            "blank": admitted.replace('resolution: "low"', 'resolution: " "'),
            "a caption transcript": good.replace(
                'text: "original captions, converted from WebVTT; not edited"\n',
                'text: "original captions, converted from WebVTT; not edited"\n' + recipe),
            "an unknown member": admitted.replace(recipe, recipe + 'extra: "x"\n'),
        }
        for why, text in refused.items():
            self.put(rel, text)
            code, out = self.run_check()
            self.assertEqual(code, 1, why)
            self.assertIn(f"front_matter_invalid@{rel}", out, why)

    def test_name_differs(self):
        src = self.root / "youtube/cloudxberry/2026-09-01-newCxb00001.md"
        src.rename(src.with_name("2026-09-02-newCxb00001.md"))
        self.assertRefused("name_differs@youtube/cloudxberry/2026-09-02-newCxb00001.md")

    def test_out_of_scope(self):
        readme = self.read("youtube/README.md")
        self.put("youtube/README.md", readme.replace("- \x60oldKept0001\x60", "- dropped"))
        self.assertRefused("out_of_scope@youtube/cloudxberry/2026-02-12-oldKept0001.md")
        self.put("youtube/README.md", readme)
        index = self.read("youtube/aidotengineer/INDEX.md")
        self.put("youtube/aidotengineer/INDEX.md", index.replace("| 2026-07-01 |", "| 2026-06-01 |"))
        code, out = self.run_check()
        self.assertTrue(any(l.startswith("out_of_scope@youtube/aidotengineer/INDEX.md:") for l in out), out)

    def test_render_differs(self):
        index = self.read("youtube/cloudxberry/INDEX.md")
        self.put("youtube/cloudxberry/INDEX.md", index.replace("Invented video newCxb00001 |", "Retitled |"))
        self.assertRefused("render_differs@youtube/cloudxberry/INDEX.md")
        self.put("youtube/cloudxberry/INDEX.md", index)
        (self.root / "youtube/cloudxberry/2026-09-01-newCxb00001.md").unlink()
        self.assertRefused("render_differs@youtube/cloudxberry/INDEX.md")
        (self.root / "youtube/cloudxberry/INDEX.md").unlink()
        self.assertRefused("render_differs@youtube/cloudxberry/INDEX.md")

    def test_row_invalid(self):
        index = self.read("youtube/aidotengineer/INDEX.md")
        self.put("youtube/aidotengineer/INDEX.md", index.replace("no English captions (noCaps00001)", "missing"))
        self.assertRefused("row_invalid@youtube/aidotengineer/INDEX.md:10")


if __name__ == "__main__":
    unittest.main()
