"""Source palantir-talks: the talks of Palantir's YouTube channels, root palantir/ (talks/<event>/,
records palantir/index/sources.jsonl of kind talk-video): a delta report only.

discover  the playlists page of each channel (CHANNELS; https://www.youtube.com/<channel>/playlists, which
          robots.txt allows; the channels' feeds /feeds/videos.xml are disallowed and not read), the
          playlists whose title names a conference (TALK_PLAYLISTS), and each such playlist's page
          (https://www.youtube.com/playlist?list=<id>; its first 100 videos, from ytInitialData).
diff      a video is new when no talk-video record and no session file has its id; the listing is not
          complete (a known talk it lacks is unlisted).
fetch, convert, apply
          nothing: a talk is transcribed by hand, outside this tool (captions by yt-dlp, else speech
          recognition; then a session file of palantir/talks/README.md). The report names the new videos.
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

NAME = "palantir-talks"
ROOT = "palantir"
COMPLETE = False
RECHECK = False
OWN_STEPS = ("fetch", "convert", "apply")
CHANNELS = ("@palantirtech", "@palantirdevelopers")
TALK_PLAYLISTS = re.compile(r"(?i)\b(aip\s?con|dev\s?con|foundry\s?con|paragon|summit|bootcamps?)\b")
WATCH = "https://www.youtube.com/watch?v="
VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}")


def initial_data(data):
    """The ytInitialData object of a YouTube page, or None."""
    m = re.search(rb"var ytInitialData = (\{.*?\});</script>", data, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1).decode("utf-8", "replace"))
    except ValueError:
        return None


def walk(node, found):
    """(kind, id, title) of each playlist or video of a ytInitialData tree, in document order."""
    if isinstance(node, dict):
        lock = node.get("lockupViewModel")
        if isinstance(lock, dict) and lock.get("contentId"):
            title = (((lock.get("metadata") or {}).get("lockupMetadataViewModel") or {}).get("title") or {}).get("content")
            kind = "playlist" if "PLAYLIST" in str(lock.get("contentType")) else "video"
            found.append((kind, lock["contentId"], title or ""))
        for key, kind, id_key in (("gridPlaylistRenderer", "playlist", "playlistId"),
                                  ("playlistVideoRenderer", "video", "videoId")):
            r = node.get(key)
            if isinstance(r, dict) and r.get(id_key):
                t = r.get("title") or {}
                title = t.get("simpleText") or "".join(x.get("text", "") for x in t.get("runs") or [])
                found.append((kind, r[id_key], title))
        for v in node.values():
            walk(v, found)
    elif isinstance(node, list):
        for v in node:
            walk(v, found)
    return found


def discover(ctx):
    items = {}
    for channel in CHANNELS:
        url = f"https://www.youtube.com/{channel}/playlists"
        dest = ctx.dir / "discover" / f"{channel.lstrip('@')}-playlists.html"
        meta = ctx.http.fetch(url, dest)
        if not meta or meta.get("status") != 200:
            ctx.say(f"  discover: {url} gave {meta and meta.get('status')}")
            continue
        playlists = [(i, t) for k, i, t in walk(initial_data(dest.read_bytes()), []) if k == "playlist"]
        for pid, title in playlists:
            if not TALK_PLAYLISTS.search(title):
                continue
            purl = "https://www.youtube.com/playlist?list=" + urllib.parse.quote(pid)
            pdest = ctx.dir / "discover" / f"playlist-{pid}.html"
            meta = ctx.http.fetch(purl, pdest)
            if not meta or meta.get("status") != 200:
                ctx.say(f"  discover: {purl} gave {meta and meta.get('status')}")
                continue
            for kind, vid, vtitle in walk(initial_data(pdest.read_bytes()), []):
                if kind == "video" and VIDEO_ID.fullmatch(vid):
                    items.setdefault(WATCH + vid, {"url": WATCH + vid, "kind": title, "title": vtitle or None,
                                                   "date": None, "playlist": pid, "channel": channel})
    return list(items.values())


def video_id(url):
    m = re.search(r"(?:v=|youtu\.be/|/embed/|/live/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else None


def known(ctx):
    out = {}
    for r in common.read_jsonl(ctx.repo / "palantir/index/sources.jsonl"):
        if r.get("kind") == "talk-video" and video_id(r["url"]):
            out[WATCH + video_id(r["url"])] = {"path": r.get("path") or "(known, not transcribed)", "kind": "talk-video",
                                               "title": r.get("title")}
    for r in common.read_jsonl(ctx.repo / "palantir/index/manifest.jsonl"):
        if r.get("class") == "talk" and video_id(r.get("source")):
            out.setdefault(WATCH + video_id(r["source"]), {"path": r["path"], "kind": "talk-video", "title": r.get("title")})
    return out


def in_scope(url):
    return url.startswith(WATCH)


def wants_recheck(ctx, item, rec):
    return False


def fetch(ctx):
    plan = common.read_jsonl(ctx.dir / "plan.jsonl")
    new = [e for e in plan if e["state"] == "new"]
    by_event = {}
    for e in new:
        by_event.setdefault(f"to transcribe by hand ({e.get('kind')})", []).append(e["url"])
    common.report(ctx, "fetch", by_event, " (nothing fetched: talks are transcribed by hand)")
    return []


def convert(ctx):
    ctx.say(f"{NAME} convert: nothing (a session file is written by hand from the transcript)")
    return []


def apply(ctx):
    ctx.say(f"{NAME} apply: nothing (talks are added by hand: palantir/talks/README.md)")
    return []
