"""Source youtube: transcripts of allowlisted YouTube channels under youtube/<channel>/
(Cloud X Berry, AI Engineer, Palantir Developers; some gemini-vertex), built by tools/youtube_build.py
with yt-dlp's download directories.

YouTube is not fetched by this tool: yt-dlp, on another machine, writes <id>.info.json and the captions
(<id>.<lang>.vtt) of each video into a dl directory, for example
  yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs 'en.*,en' --sub-format vtt
         --write-info-json --sleep-requests 2 -o '%(id)s.%(ext)s' <channel URL>/videos
and the directory is copied here and given with --dl (repeatable).

discover  the *.info.json of each --dl directory: id, channel, upload date, title.
diff      a video is new when no file under youtube/ names its id; the listing is not complete.
fetch     nothing (yt-dlp elsewhere); convert and apply: python3 -I -B tools/youtube_build.py
          <dl-dir>... [--de16 <file>] (run by apply with --apply; with --dry-run, or while the tool is not
          in this repository, only printed), then the lines of SHA256SUMS of the files it changed.
"""
import json
import re
import subprocess

import importlib.util
import pathlib
import sys

if "corpus_refresh_common" not in sys.modules:  # loaded alone, as in the tests
    _spec = importlib.util.spec_from_file_location("corpus_refresh_common", pathlib.Path(__file__).with_name("common.py"))
    sys.modules["corpus_refresh_common"] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(sys.modules["corpus_refresh_common"])
common = sys.modules["corpus_refresh_common"]

NAME = "youtube"
ROOT = "youtube"
COMPLETE = False
RECHECK = False
OWN_STEPS = ("fetch", "convert", "apply")
WATCH = "https://www.youtube.com/watch?v="
ID_IN_NAME = re.compile(r"([A-Za-z0-9_-]{11})\.md\Z")


def dl_dirs(ctx):
    return [pathlib.Path(d) for d in ctx.options.get("dl") or []]


def discover(ctx):
    items = []
    if not dl_dirs(ctx):
        ctx.say(f"  {NAME} discover: no --dl directory given; nothing listed")
    for d in dl_dirs(ctx):
        for info in sorted(d.glob("*.info.json")):
            try:
                j = json.loads(info.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            vid = j.get("id") or info.name[:-len(".info.json")]
            if j.get("_type", "video") != "video" or not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
                continue  # a channel's or playlist's info.json, not a video
            if j.get("was_live") is True or j.get("live_status") in ("is_live", "was_live", "post_live", "is_upcoming"):
                continue  # livestreams are out of scope (youtube_build.is_live)
            date = j.get("upload_date") or ""
            items.append({"url": WATCH + vid, "kind": j.get("channel") or j.get("uploader") or "unknown",
                          "title": j.get("title"), "date": f"{date[:4]}-{date[4:6]}-{date[6:8]}" if len(date) == 8 else None,
                          "captions": sorted(p.name[len(vid) + 1:] for p in d.glob(vid + ".*.vtt"))})
    return items


def known(ctx):
    out = {}
    root = ctx.repo / ROOT
    if root.is_dir():
        for f in sorted(root.rglob("*.md")):
            m = ID_IN_NAME.search(f.name)
            vid = (common.front_matter(f.read_bytes()).get("video_id") or (m.group(1) if m else None))
            if vid:
                out[WATCH + vid] = {"path": str(f.relative_to(ctx.repo)), "kind": f.parent.name, "title": None}
        for index in sorted(root.glob("*/INDEX.md")):  # kept videos without English captions have a row, no file
            for vid in re.findall(r"no English captions \(([A-Za-z0-9_-]{11})\)", index.read_text(encoding="utf-8")):
                out.setdefault(WATCH + vid, {"path": str(index.relative_to(ctx.repo)), "kind": index.parent.name, "title": None})
    return out


def in_scope(url):
    return url.startswith(WATCH)


def wants_recheck(ctx, item, rec):
    return False


def command(ctx):
    cmd = ["python3", "-I", "-B", "tools/youtube_build.py"] + [str(d) for d in dl_dirs(ctx)]
    if ctx.options.get("de16"):
        cmd += ["--de16", ctx.options["de16"]]
    return cmd


def fetch(ctx):
    ctx.say(f"{NAME} fetch: nothing (yt-dlp writes the dl directories on another machine; see this module's help)")
    return []


def convert(ctx):
    ctx.say(f"{NAME} convert: by apply: {' '.join(command(ctx))}")
    return []


def tree(repo):
    root = repo / ROOT
    return {str(p.relative_to(repo)): common.sha256(p.read_bytes()) for p in sorted(root.rglob("*")) if p.is_file()} \
        if root.is_dir() else {}


def apply(ctx):
    plan = common.read_jsonl(ctx.dir / "plan.jsonl")
    new = [e["url"] for e in plan if e["state"] == "new"]
    tool = ctx.repo / "tools" / "youtube_build.py"
    if ctx.dry_run or not dl_dirs(ctx) or not tool.is_file():
        why = "dry run" if ctx.dry_run else ("no --dl" if not dl_dirs(ctx) else "tools/youtube_build.py is not in this repository")
        common.report(ctx, "apply", {"new": new} if new else {}, f" (not run: {why}; would run: {' '.join(command(ctx))})")
        return []
    before = tree(ctx.repo)
    done = subprocess.run(command(ctx), cwd=ctx.repo, capture_output=True, text=True)
    ctx.say(f"{NAME} apply: {' '.join(command(ctx))}: exit {done.returncode}")
    for line in (done.stdout + done.stderr).strip().splitlines()[-5:]:
        ctx.say(f"  {line}")
    after = tree(ctx.repo)
    written = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    common.update_sums(ctx.repo, written)
    if done.returncode != 0:
        raise SystemExit(f"{NAME} apply: youtube_build.py exited {done.returncode}")
    return written
