"""Build the root youtube/ from yt-dlp downloads: raw caption text of allowlisted channels, no edits.

  python3 -I -B tools/youtube_build.py <dl-dir> [<dl-dir> ...] [--de16 <file>]

Each <dl-dir> holds yt-dlp output: <id>.info.json and <id>.<lang>.vtt. For a video found in several,
the fullest metadata (with a duration, then the latest fetch, then the later dir) and the caption file
of the later dir are used. --de16 names the videos kept regardless of their date (one URL or id a line);
when omitted, existing kept IDs and lines are preserved from youtube/README.md. The rule
(specs/youtube.md, youtube/channels.yaml): allowlisted channels in ci/check_youtube.py CHANNELS,
uploaded on or after the channel cutoff (CHANNEL_CUTOFFS) or listed in kept, never a livestream.
Existing multimodal gemini-vertex transcripts are preserved even when a .vtt file is present in --dl.
Existing captionless INDEX.md rows whose metadata is absent from --dl are also preserved.
For each kept video with an English caption track (en-orig, else en, else another en* track) the tool
writes youtube/<channel>/<YYYY-MM-DD>-<id>.md; then each channel's INDEX.md and youtube/README.md.
It writes only files whose bytes change and removes the transcripts of videos outside the rule; a
transcript of a kept video whose captions are not in the given dirs is left as it is. It does not touch
SHA256SUMS. Python 3, standard library only; reads no credential and opens no network.
"""
import datetime
import html
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("check_youtube", ROOT / "ci" / "check_youtube.py")
cy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cy)

FOLDERS = {name: folder for folder, name in cy.CHANNELS.items()}
STAMP_EVERY = 30
TIMING = re.compile(
    r"(?:([0-9]+):)?([0-9]{2}):([0-9]{2})\.([0-9]{3})[ \t]+-->"
    r"(?:[ \t]+(?:([0-9]+):)?([0-9]{2}):([0-9]{2})\.([0-9]{3}))?"
)
ROLLING_GAP_SECONDS = 0.5
TAG = re.compile(r"<[^>]*>")
URL_ID = re.compile(r"(?:[?&]v=|youtu\.be/|^)([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])")


def stamp(seconds):
    t = int(seconds)
    h, m, s = t // 3600, t % 3600 // 60, t % 60
    return f"[{h}:{m:02d}:{s:02d}]" if h else f"[{m:02d}:{s:02d}]"


def length(info):
    d = info.get("duration")
    if isinstance(d, (int, float)) and d >= 0:
        t = int(d)
        h, m, s = t // 3600, t % 3600 // 60, t % 60
        return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
    return "unknown"


def caption_lines(vtt):
    """(start seconds, text) of each new caption line of a WebVTT file, the rolling repeats removed.

    A cue's lines are its text after the timing line, tags removed, entities unescaped and white
    space collapsed. A cue whose first lines repeat the last lines already taken is collapsed only
    when it is temporally continuous (start <= prev_end + ROLLING_GAP_SECONDS); genuine repeated
    speech spoken after a clear pause (start > prev_end + ROLLING_GAP_SECONDS) is preserved."""
    taken = []
    prev_end = None
    for block in re.split(r"\n{2,}", vtt.replace("\r\n", "\n").replace("\r", "\n")):
        lines = block.split("\n")
        at = next((i for i, l in enumerate(lines) if "-->" in l), None)
        m = TIMING.match(lines[at].strip()) if at is not None else None
        if not m:
            continue
        start = int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
        end = (int(m.group(5) or 0) * 3600 + int(m.group(6)) * 60 + int(m.group(7)) + int(m.group(8)) / 1000
               if m.group(6) is not None else None)
        text = [" ".join(html.unescape(TAG.sub("", l)).split()) for l in lines[at + 1:]]
        text = [t for t in text if t]
        adjacent = prev_end is not None and start <= prev_end + ROLLING_GAP_SECONDS
        recent = [t for _, t in taken[-len(text):]] if text else []
        k = 0
        if adjacent:
            for n in range(min(len(text), len(recent)), 0, -1):
                if text[:n] == recent[-n:]:
                    k = n
                    break
        taken.extend((start, t) for t in text[k:])
        prev_end = end
    return taken


def paragraphs(lines):
    """The lines as paragraphs, each opened by the stamp of its first line, a new one every 30 s."""
    out, start, buf = [], None, []
    for t, text in lines:
        if start is None or t >= start + STAMP_EVERY:
            if buf:
                out.append(stamp(start) + " " + " ".join(buf))
            start, buf = t, []
        buf.append(text)
    if buf:
        out.append(stamp(start) + " " + " ".join(buf))
    return "\n\n".join(out)


def pick_track(tracks):
    """The English track: en-orig, else en, else the first other en* in byte order."""
    for lang in ("en-orig", "en"):
        if lang in tracks:
            return lang
    others = sorted(l for l in tracks if l == "en" or l.startswith("en-"))
    return others[0] if others else None


def captions_kind(info, lang, vtt):
    if lang in (info.get("subtitles") or {}):
        return "uploader"
    if lang in (info.get("automatic_captions") or {}):
        return "youtube-automatic"
    return "youtube-automatic" if "<c>" in vtt else "uploader"


def fetched(info):
    epoch = info.get("epoch")
    day = (datetime.datetime.fromtimestamp(epoch, datetime.timezone.utc).date().isoformat()
           if isinstance(epoch, (int, float)) else "unknown")
    v = info.get("_version")
    v = v.get("version") if isinstance(v, dict) else v
    return f"{day} (yt-dlp {v})" if isinstance(v, str) and v else day


def render_transcript(fm, body):
    head = "".join(f"{k}: {json.dumps(fm[k], ensure_ascii=False)}\n" for k in cy.FIELDS)
    return f"---\n{head}---\n# {cy.one_line(fm['title'])}\n\n{body or '(the caption file holds no text)'}\n"


def load_existing_kept(readme_path):
    if not readme_path.is_file():
        return [], {}
    ids, lines = [], {}
    in_kept = False
    for line in readme_path.read_text(encoding="utf-8").splitlines():
        if line == cy.KEPT_HEADING:
            in_kept = True
            continue
        if in_kept and line.startswith("#"):
            break
        if in_kept:
            m = cy.KEPT_LINE.match(line)
            if m:
                vid = m.group(1)
                if vid not in ids:
                    ids.append(vid)
                lines.setdefault(vid, line)
    return ids, lines


def render_readme(kept, infos, counts, kept_lines=None, root=ROOT):
    kept_lines = kept_lines or {}
    chan_summary = ", ".join(f"{name} (from {cy.CHANNEL_CUTOFFS.get(folder, cy.CUTOFF)})"
                             for folder, name in cy.CHANNELS.items())
    lines = [
        "Rendered by \x60python3 -I -B tools/youtube_build.py\x60; do not edit it by hand.",
        "",
        f"# youtube/: transcripts of {len(cy.CHANNELS)} allowlisted YouTube channels",
        "",
        "Each file here is a transcript of one video: class `transcript`, for personal study. Files come in"
        " two distinct kinds recorded in their `captions` front-matter field: YouTube English captions"
        " (`youtube-automatic` or `uploader`, converted from WebVTT and not edited) and multimodal Vertex AI"
        " Gemini transcripts (`gemini-vertex`, audio and visual slides transcribed with recorded recipe fields"
        " `prompt_version`, `fps`, `resolution`, `chunk_seconds`, `covered_seconds`). It says what was spoken"
        " or shown in the video; automatic speech recognition and model transcription can mishear names and"
        " terms. It is never a decision, a route or a rule of this host, and never evidence of a publisher's"
        " documentation. Cite a passage as `path` and its `[MM:SS]` stamp; check it against the video when"
        " the words matter.",
        "",
        "| Folder | Channel | In scope | With transcripts | Without |",
        "| --- | --- | --- | --- | --- |",
    ]
    for folder, name in cy.CHANNELS.items():
        n, w = counts.get(folder, (0, 0))
        idx_cell = (f"([INDEX.md]({folder}/INDEX.md))"
                    if (root / "youtube" / folder / "INDEX.md").is_file() or n > 0
                    else "(no transcripts yet)")
        lines.append(f"| \x60{folder}/\x60 {idx_cell} | {name} | {n} | {w} | {n - w} |")
    lines += [
        "",
        "A transcript is `<channel>/<YYYY-MM-DD>-<video id>.md`: a front matter (title, channel, video_id, url,"
        " upload_date, duration, captions `youtube-automatic`, `uploader`, or `gemini-vertex`, track, fetched,"
        " text; multimodal files also hold the 5 recipe fields) and the transcript lines, rolling automatic-"
        "caption overlaps removed while preserving genuine repeated speech across pauses, HTML entities"
        " unescaped, in paragraphs opened by a `[MM:SS]` or `[H:MM:SS]` stamp about every 30 seconds. Search"
        " them with `rg -n -i '<words>' youtube/`; each `INDEX.md` lists a channel's videos newest first.",
        "",
        "## Scope",
        "",
        f"Allowlisted channels pinned in \x60youtube/channels.yaml\x60: {chan_summary}; plus the videos listed"
        " below whatever their date; no livestreams. Raw text only, no decisions or routes; newest first."
        " Existing multimodal `gemini-vertex` transcripts are preserved when WebVTT captions appear in `--dl`."
        " The contract is \x60specs/youtube.md\x60; \x60python3 -I -B ci/check_youtube.py\x60 holds it.",
        "",
        "## Refresh",
        "",
        "Download each channel's videos with yt-dlp (\x60--skip-download --write-info-json --write-subs"
        " --write-auto-subs --sub-langs 'en.*,en' --sub-format vtt -o '%(id)s.%(ext)s'\x60), then run, from the"
        " corpus root:",
        "",
        "    python3 -I -B tools/youtube_build.py <dl-dir> [<dl-dir> ...] [--de16 <file of the kept URLs>]",
        "",
        "then regenerate \x60SHA256SUMS\x60 and run \x60./check\x60. The tool rewrites only files whose bytes change,"
        " preserves existing `gemini-vertex` transcripts, captionless `INDEX.md` rows and kept-list lines whose"
        " metadata is absent from `--dl`, removes the transcripts of videos outside the scope, and keeps a"
        " transcript whose captions are not in the given directories.",
        "",
        cy.KEPT_HEADING,
        "",
    ]
    for vid in kept:
        info = infos.get(vid)
        d = (info or {}).get("upload_date") or ""
        if info and re.fullmatch(r"[0-9]{8}", d):
            lines.append(f"- \x60{vid}\x60 {d[:4]}-{d[4:6]}-{d[6:]} {cy.one_line(info.get('title') or '')}")
        elif vid in kept_lines:
            lines.append(kept_lines[vid])
        else:
            lines.append(f"- \x60{vid}\x60 (no metadata downloaded)")
    return "\n".join(lines) + "\n"


KEEP = ("_type", "id", "title", "channel", "upload_date", "duration", "epoch", "_version", "was_live", "live_status")


def slim(info):
    """Only the fields the build reads; a yt-dlp info.json can hold 10 MB of formats."""
    out = {k: info[k] for k in KEEP if k in info}
    for k in ("subtitles", "automatic_captions"):
        out[k] = {lang: True for lang in (info.get(k) or {}) if lang == "en" or lang.startswith("en-")}
    return out


def load(dirs):
    """Metadata by id (the fullest) and caption files by id and language (the later dir wins)."""
    infos, rank, tracks = {}, {}, {}
    for order, d in enumerate(dirs):
        for p in sorted(pathlib.Path(d).glob("*.info.json")):
            try:
                info = json.loads(p.read_text(encoding="utf-8"))
            except ValueError:
                print(f"unreadable {p}")
                continue
            if not isinstance(info, dict) or info.get("_type", "video") != "video":
                continue
            info = slim(info)
            vid = info.get("id")
            if not isinstance(vid, str) or not cy.ID.match(vid):
                continue
            r = (info.get("duration") is not None, info.get("epoch") or 0, order)
            if vid not in rank or r > rank[vid]:
                infos[vid], rank[vid] = info, r
        for p in sorted(pathlib.Path(d).glob("*.vtt")):
            m = re.fullmatch(r"([A-Za-z0-9_-]{11})\.(en(?:-[A-Za-z0-9]+)*)\.vtt", p.name)
            if m:
                tracks.setdefault(m.group(1), {})[m.group(2)] = p
    return infos, tracks


def is_live(info):
    return (info.get("was_live") is True or info.get("live_status") in ("is_live", "was_live", "post_live", "is_upcoming")
            or cy.LIVESTREAM.search(info.get("title") or "") is not None)


def write(root, path, text, stats):
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        stats["unchanged"] += 1
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    stats["written"] += 1
    print(f"wrote {path.relative_to(root).as_posix()}")


def build(dirs, de16_text, root=ROOT):
    existing_ids, kept_lines = load_existing_kept(root / "youtube" / "README.md")
    if de16_text is None:
        kept = existing_ids
    else:
        kept = []
        for line in de16_text.splitlines():
            m = URL_ID.search(line.strip())
            if m and m.group(1) not in kept:
                kept.append(m.group(1))
    infos, tracks = load(dirs)
    multi_by_id = {}
    for folder in cy.CHANNELS:
        d = root / "youtube" / folder
        for p in sorted(d.glob("*.md")) if d.is_dir() else []:
            m = cy.NAME.match(p.name)
            if not m:
                continue
            raw_text = p.read_text(encoding="utf-8")
            fm = cy.front_matter(raw_text)
            if fm and fm.get("captions") == cy.MULTIMODAL:
                if not cy.fields_valid(fm, folder):
                    raise SystemExit(f"invalid multimodal transcript: {p.relative_to(root).as_posix()}")
                key = (folder, fm["video_id"])
                if key in multi_by_id:
                    raise SystemExit(f"duplicate multimodal transcript for {fm['video_id']}: {p.relative_to(root).as_posix()}")
                multi_by_id[key] = (p, fm)
            elif fm is None:
                if re.search(r'''^captions:\s*["']?gemini-vertex["']?\s*$''', raw_text, re.M):
                    raise SystemExit(f"unparseable multimodal transcript: {p.relative_to(root).as_posix()}")
                raise SystemExit(f"unparseable transcript: {p.relative_to(root).as_posix()}")
    stats = {"written": 0, "unchanged": 0, "removed": 0}
    rows = {folder: {} for folder in cy.CHANNELS}
    judged = set()
    for vid in sorted(infos):
        info = infos[vid]
        folder = FOLDERS.get(info.get("channel"))
        raw = str(info.get("upload_date") or "")
        if folder is None:
            if isinstance(info.get("channel"), str) and info.get("channel"):
                judged.add(vid)
            continue
        if not re.fullmatch(r"[0-9]{8}", raw):
            continue
        judged.add(vid)
        date = f"{raw[:4]}-{raw[4:6]}-{raw[6:]}"
        title = info.get("title") or vid
        if is_live(info) or not cy.in_scope(date, vid, title, kept, channel=folder):
            continue
        row = {"date": date, "id": vid, "title": title, "length": length(info), "file": None}
        target, existing_fm = multi_by_id.get((folder, vid), (root / "youtube" / folder / f"{date}-{vid}.md", None))
        if target.is_file():
            existing_fm = existing_fm or cy.front_matter(target.read_text(encoding="utf-8"))
            if (
                existing_fm
                and existing_fm.get("captions") == cy.MULTIMODAL
                and cy.fields_valid(existing_fm, folder)
                and cy.in_scope(existing_fm["upload_date"], vid, existing_fm["title"], kept, channel=folder)
            ):
                row["file"] = target.name
                row["date"] = existing_fm["upload_date"]
                row["title"] = existing_fm["title"]
                row["length"] = existing_fm["duration"]
                stats["unchanged"] += 1
                print(f"kept {target.relative_to(root).as_posix()} (multimodal gemini-vertex transcript preserved)")
                rows[folder][vid] = row
                continue
        target = root / "youtube" / folder / f"{date}-{vid}.md"
        lang = pick_track(tracks.get(vid, {}))
        if lang:
            vtt = tracks[vid][lang].read_text(encoding="utf-8")
            fm = {"title": title, "channel": cy.CHANNELS[folder], "video_id": vid,
                  "url": "https://www.youtube.com/watch?v=" + vid, "upload_date": date, "duration": row["length"],
                  "captions": captions_kind(info, lang, vtt), "track": lang, "fetched": fetched(info), "text": cy.TEXT}
            row["file"] = f"{date}-{vid}.md"
            write(root, target, render_transcript(fm, paragraphs(caption_lines(vtt))), stats)
        rows[folder][vid] = row
    for folder in cy.CHANNELS:
        d = root / "youtube" / folder
        idx_path = d / "INDEX.md"
        old_captionless = []
        if idx_path.is_file():
            parsed_rows, _ = cy.parse_index(idx_path.read_text(encoding="utf-8"))
            old_captionless = [r for r in parsed_rows if r["file"] is None]
        for p in sorted(d.glob("*.md")) if d.is_dir() else []:
            m = cy.NAME.match(p.name)
            if not m:
                continue
            vid = m.group(2)
            row = rows[folder].get(vid)
            if row and row["file"] == p.name:
                continue
            fm = cy.front_matter(p.read_text(encoding="utf-8"))
            known_out = vid in judged and row is None
            if (row and row["file"] is None and fm and fm["video_id"] == vid
                    and cy.in_scope(fm["upload_date"], vid, fm["title"], kept, channel=folder)) or (
                    not known_out and row is None and fm and cy.fields_valid(fm, folder)
                    and cy.in_scope(fm["upload_date"], vid, fm["title"], kept, channel=folder)):
                rows[folder][vid] = {"date": fm["upload_date"], "id": vid, "title": fm["title"],
                                     "length": fm["duration"], "file": p.name}
                why = "multimodal gemini-vertex transcript preserved" if fm.get("captions") == cy.MULTIMODAL else "no captions in the given dirs"
                print(f"kept {p.relative_to(root).as_posix()} ({why})")
                continue
            p.unlink()
            stats["removed"] += 1
            print(f"removed {p.relative_to(root).as_posix()}")
        for r in old_captionless:
            vid = r["id"]
            if vid not in judged and vid not in rows[folder] and cy.in_scope(r["date"], vid, r["title"], kept, channel=folder):
                rows[folder][vid] = {"date": r["date"], "id": vid, "title": r["title"], "length": r["length"], "file": None}
        if rows[folder] or idx_path.is_file():
            write(root, idx_path, cy.render_index(folder, list(rows[folder].values())), stats)
    counts = {f: (len(r), sum(1 for x in r.values() if x["file"])) for f, r in rows.items()}
    write(root, root / "youtube" / "README.md", render_readme(kept, infos, counts, kept_lines=kept_lines, root=root), stats)
    for folder, (n, w) in counts.items():
        size = sum(p.stat().st_size for p in (root / "youtube" / folder).glob("*.md"))
        print(f"{folder}: {n} in scope, {w} with English captions, {n - w} without, {size} bytes")
    print(f"youtube: {stats['written']} written, {stats['unchanged']} unchanged, {stats['removed']} removed")
    return 0


def main(argv):
    dirs, de16, i = [], None, 0
    while i < len(argv):
        if argv[i] == "--de16" and i + 1 < len(argv):
            de16, i = argv[i + 1], i + 2
        elif argv[i].startswith("-"):
            dirs = []
            break
        else:
            dirs.append(argv[i])
            i += 1
    if not dirs or not all(pathlib.Path(d).is_dir() for d in dirs):
        sys.stderr.write("usage: python3 -I -B tools/youtube_build.py <dl-dir> [<dl-dir> ...] [--de16 <file>]\n")
        return 2
    de16_text = pathlib.Path(de16).read_text(encoding="utf-8") if de16 is not None else None
    return build(dirs, de16_text)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
