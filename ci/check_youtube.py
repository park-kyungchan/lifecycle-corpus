"""Check the root youtube/ of this corpus against specs/youtube.md, and render a channel's INDEX.md.

  python3 -I -B ci/check_youtube.py    one line `<code>@<path>[:<line>]` per refusal, then a summary

The tree checked is the directory that holds this file's ci/. While youtube/README.md does not exist,
nothing is checked: the program prints `youtube: no root` and exits 0. Otherwise every file under
youtube/ is the README, a channel's INDEX.md or a transcript `<channel>/<YYYY-MM-DD>-<id>.md` whose
front matter holds the fields of FIELDS; no file holds a video outside the scope rule; and each
INDEX.md equals its rendering from the transcripts and its own rows of videos without captions.
tools/youtube_build.py imports the rendering from here. Python 3, standard library only; no network.
"""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = "youtube/README.md"
CHANNELS_YAML = "youtube/channels.yaml"
CHANNELS = {"cloudxberry": "Cloud X Berry", "aidotengineer": "AI Engineer", "palantirdev": "Palantir Developers"}
CHANNEL_CUTOFFS = {"cloudxberry": "2026-06-05", "aidotengineer": "2026-06-05", "palantirdev": "2024-01-01"}
CHANNEL_ID_RE = re.compile(r"UC[A-Za-z0-9_-]{22}\Z")
CUTOFF = "2026-06-05"
FIELDS = ("title", "channel", "video_id", "url", "upload_date", "duration", "captions", "track", "fetched", "text")
CAPTIONS = ("youtube-automatic", "uploader", "gemini-vertex")
MULTIMODAL = "gemini-vertex"
RECIPE = ("prompt_version", "fps", "resolution", "chunk_seconds", "covered_seconds")
TEXT = "original captions, converted from WebVTT; not edited"
TEXTS = (TEXT, "multimodal audio and visual slides transcribed via Vertex AI Gemini")
ID = re.compile(r"[A-Za-z0-9_-]{11}\Z")
NAME = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2})-([A-Za-z0-9_-]{11})\.md\Z")
DURATION = re.compile(r"(?:[0-9]+:[0-5][0-9]|[1-9][0-9]*:[0-5][0-9]:[0-5][0-9]|unknown)\Z")
TRACK = re.compile(r"en(?:-[A-Za-z0-9]+)*\Z")
FETCHED = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?: \((?:yt-dlp|ap-yt-transcribe) [^()]+\))?\Z")
KEPT_HEADING = "## Kept regardless of the date"
KEPT_LINE = re.compile(r"- \x60([A-Za-z0-9_-]{11})\x60")
LIVESTREAM = re.compile(r"livestream", re.I)
NO_CAPTIONS = "no English captions"
HEADER = "| Date | Title | Length | File |"
SEPARATOR = "| --- | --- | --- | --- |"
CELL_SPLIT = re.compile(r"(?<!\\)\|")


def is_date(s):
    try:
        return datetime.date.fromisoformat(s).isoformat() == s
    except ValueError:
        return False


def in_scope(date, video_id, title, kept, channel=None):
    """The scope rule: uploaded on or after the channel cutoff (or CUTOFF), or kept by id; never a livestream."""
    cutoff = CHANNEL_CUTOFFS.get(channel, CUTOFF) if channel else CUTOFF
    return (date >= cutoff or video_id in kept) and not LIVESTREAM.search(title or "")


def check_channels_yaml(root):
    """Stdlib cross-check of youtube/channels.yaml against CHANNELS, UC* IDs, and authority tiers."""
    p = root / CHANNELS_YAML
    if not p.is_file():
        return []
    faults = []
    entries = []
    cur = None
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("- folder:"):
            if cur is not None:
                entries.append(cur)
            cur = {"folder": line.split(":", 1)[1].strip()}
        elif line.startswith("exclusions:") or line.startswith("dedup_key:"):
            if cur is not None:
                entries.append(cur)
                cur = None
        elif cur is not None and ":" in line:
            k, v = line.split(":", 1)
            cur[k.strip()] = v.strip().strip('"').strip("'")
    if cur is not None:
        entries.append(cur)
    seen = {}
    for e in entries:
        folder = e.get("folder", "")
        if folder not in CHANNELS:
            faults.append(f"channels_yaml_invalid@{CHANNELS_YAML}")
            continue
        seen[folder] = e
        if e.get("channel_name") != CHANNELS[folder]:
            faults.append(f"channels_yaml_invalid@{CHANNELS_YAML}")
        if not CHANNEL_ID_RE.match(e.get("channel_id", "")):
            faults.append(f"channels_yaml_invalid@{CHANNELS_YAML}")
        if e.get("source_class") != "transcript":
            faults.append(f"channels_yaml_invalid@{CHANNELS_YAML}")
        tier = e.get("authority_tier")
        expected_tier = "3" if folder == "palantirdev" else "4"
        if tier != expected_tier:
            faults.append(f"channels_yaml_invalid@{CHANNELS_YAML}")
    if set(seen) != set(CHANNELS):
        faults.append(f"channels_yaml_invalid@{CHANNELS_YAML}")
    return faults


def kept_ids(readme_text):
    """The ids listed under KEPT_HEADING of the README, up to the next heading."""
    ids, inside = [], False
    for line in readme_text.splitlines():
        if line.startswith("#"):
            inside = line == KEPT_HEADING
            continue
        m = KEPT_LINE.match(line)
        if inside and m:
            ids.append(m.group(1))
    return ids


def front_matter(text):
    """The front matter of a transcript as a dict of FIELDS in order, then all of RECIPE or none, else None."""
    lines = text.split("\n")
    n = len(FIELDS)
    if len(lines) < n + 2 or lines[0] != "---":
        return None
    keys = FIELDS
    if lines[n + 1] != "---":
        keys = FIELDS + RECIPE
        if len(lines) < len(keys) + 2 or lines[len(keys) + 1] != "---":
            return None
    out = {}
    for key, line in zip(keys, lines[1:len(keys) + 1]):
        if not line.startswith(key + ": "):
            return None
        try:
            value = json.loads(line[len(key) + 2:])
        except ValueError:
            return None
        if not isinstance(value, str):
            return None
        out[key] = value
    return out


def fields_valid(fm, channel):
    vid = fm["video_id"]
    return (fm["title"].strip() != "" and fm["channel"] == CHANNELS[channel] and ID.match(vid) is not None
            and fm["url"] == "https://www.youtube.com/watch?v=" + vid and is_date(fm["upload_date"])
            and DURATION.match(fm["duration"]) is not None and fm["captions"] in CAPTIONS
            and TRACK.match(fm["track"]) is not None and FETCHED.match(fm["fetched"]) is not None
            and fm["text"] in TEXTS and recipe_valid(fm))


def recipe_valid(fm):
    """The members of RECIPE are all there or none, and only on a multimodal transcript, each not blank."""
    held = [k for k in RECIPE if k in fm]
    if not held:
        return True
    return fm["captions"] == MULTIMODAL and len(held) == len(RECIPE) and all(fm[k].strip() != "" for k in RECIPE)


def one_line(title):
    return " ".join(title.split())


def render_index(channel, rows):
    """INDEX.md of a channel from rows {date, id, title, length, file or None}, newest first."""
    rows = sorted(rows, key=lambda r: (r["date"], r["id"]), reverse=True)
    with_file = sum(1 for r in rows if r["file"])
    out = [
        "Rendered by \x60python3 -I -B tools/youtube_build.py\x60 from yt-dlp metadata and the transcripts beside this file; do not edit it by hand.",
        "",
        f"# {CHANNELS[channel]}: caption transcripts, newest first",
        "",
        f"{len(rows)} videos in scope: {with_file} with English captions, {len(rows) - with_file} without. "
        "Each file is the raw caption text of one video, never a decision; see ../README.md.",
        "",
        HEADER,
        SEPARATOR,
    ]
    for r in rows:
        title = one_line(r["title"]).replace("|", "\\|")
        cell = f"[{r['file']}]({r['file']})" if r["file"] else f"{NO_CAPTIONS} ({r['id']})"
        out.append(f"| {r['date']} | {title} | {r['length']} | {cell} |")
    return "\n".join(out) + "\n"


def parse_index(text):
    """The rows of an INDEX.md table as (rows, [bad line numbers]); a row's file is None without captions."""
    lines = text.split("\n")
    rows, bad = [], []
    try:
        at = lines.index(HEADER)
    except ValueError:
        return rows, bad
    for n in range(at + 2, len(lines)):
        line = lines[n]
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in CELL_SPLIT.split(line)[1:-1]]
        if len(cells) != 4 or not is_date(cells[0]):
            bad.append(n + 1)
            continue
        m = re.fullmatch(r"\[(.+)\]\((.+)\)", cells[3])
        nc = re.fullmatch(re.escape(NO_CAPTIONS) + r" \(([A-Za-z0-9_-]{11})\)", cells[3])
        if m and m.group(1) == m.group(2) and NAME.match(m.group(1)):
            vid, f = NAME.match(m.group(1)).group(2), m.group(1)
        elif nc:
            vid, f = nc.group(1), None
        else:
            bad.append(n + 1)
            continue
        rows.append({"date": cells[0], "id": vid, "title": cells[1].replace("\\|", "|"), "length": cells[2],
                     "file": f, "line": n + 1})
    return rows, bad


def check(root):
    """The refusals of the tree at root, as lines `<code>@<path>[:<line>]`, and the count of its files."""
    out = []
    out.extend(check_channels_yaml(root))
    kept = set(kept_ids((root / README).read_text(encoding="utf-8")))
    files = sorted(p.relative_to(root).as_posix() for p in (root / "youtube").rglob("*") if p.is_file())
    transcripts = {}
    for rel in files:
        parts = rel.split("/")
        if rel in (README, CHANNELS_YAML):
            continue
        if len(parts) != 3 or parts[1] not in CHANNELS:
            out.append(f"file_unexpected@{rel}")
            continue
        channel, name = parts[1], parts[2]
        if name == "INDEX.md":
            continue
        m = NAME.match(name)
        if not m:
            out.append(f"file_unexpected@{rel}")
            continue
        fm = front_matter((root / rel).read_text(encoding="utf-8"))
        if fm is None or not fields_valid(fm, channel):
            out.append(f"front_matter_invalid@{rel}")
            continue
        if (m.group(1), m.group(2)) != (fm["upload_date"], fm["video_id"]):
            out.append(f"name_differs@{rel}")
            continue
        if not in_scope(fm["upload_date"], fm["video_id"], fm["title"], kept, channel=channel):
            out.append(f"out_of_scope@{rel}")
        transcripts.setdefault(channel, {})[fm["video_id"]] = {
            "date": fm["upload_date"], "id": fm["video_id"], "title": fm["title"], "length": fm["duration"], "file": name}
    for channel in CHANNELS:
        rel = f"youtube/{channel}/INDEX.md"
        own = transcripts.get(channel, {})
        if not (root / rel).is_file():
            if own:
                out.append(f"render_differs@{rel}")
            continue
        text = (root / rel).read_text(encoding="utf-8")
        rows, bad = parse_index(text)
        out.extend(f"row_invalid@{rel}:{n}" for n in bad)
        merged = dict(own)
        for r in rows:
            if not in_scope(r["date"], r["id"], r["title"], kept, channel=channel):
                out.append(f"out_of_scope@{rel}:{r['line']}")
            if r["file"] is None and r["id"] not in merged:
                merged[r["id"]] = r
        if render_index(channel, list(merged.values())) != text:
            out.append(f"render_differs@{rel}")
    return out, len(files)


def main(argv):
    if argv:
        sys.stderr.write("usage: python3 -I -B ci/check_youtube.py\n")
        return 2
    if not (ROOT / README).is_file():
        print("youtube: no root")
        return 0
    refusals, files = check(ROOT)
    for line in refusals:
        print(line)
    print(f"youtube: {files} files, {len(refusals)} errors")
    return 1 if refusals else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
