"""Check the quality of the transcripts under youtube/ against specs/youtube.md (R16 to R18).

  python3 -I -B ci/check_transcripts.py [<root>] [--json]

<root> is the corpus root (default: the directory that holds this file's ci/). Each file
`youtube/<folder>/<YYYY-MM-DD>-<id>.md` is read and told apart by its front matter:
  captions   `captions` is youtube-automatic or uploader: counted, not checked;
  legacy     `captions` is gemini-vertex without the five recipe members: counted, not checked;
  multimodal `captions` is gemini-vertex with the five recipe members: checked by
             timestamps       the stamps `[MM:SS]` / `[H:MM:SS]` never fall,
             covered          `covered_seconds` is at least 95 percent of `duration` (skipped when unknown),
             last_timestamp   the last stamp is within 5 percent of `duration`, before or after it (skipped when unknown),
             repeat           no passage of 200 characters occurs more than twice,
             visual           a `[VISUAL @ ...` block lies in every 10 minutes (no gap above 600 seconds from 0 to the end).
A file whose front matter cannot be read is failing with the check `front_matter`.
Output: one line `<path> <check>` for each failed check, then
`transcripts: <n> files, <c> captions, <l> legacy, <m> multimodal, <f> failing`; exit 1 when a file fails, else 0.
`--json` prints the same as one object. Reads files under youtube/ only. Python 3, standard library only; no network.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-[A-Za-z0-9_-]{11}\.md\Z")
FIELDS = ("title", "channel", "video_id", "url", "upload_date", "duration", "captions", "track", "fetched", "text")
RECIPE = ("prompt_version", "fps", "resolution", "chunk_seconds", "covered_seconds")
DURATION = re.compile(r"(?:([0-9]+):)?([0-9]+):([0-5][0-9])\Z")
STAMP = re.compile(r"^\[(?:([0-9]+):)?([0-9]{1,2}):([0-9]{2})\](?=\s|$)", re.M)
VISUAL = re.compile(r"^\[VISUAL @ (?:([0-9]+):)?([0-9]{1,2}):([0-9]{2})\]", re.M)
PASSAGE = 200
MAX_OCCURRENCES = 2
COVER = 0.95
EDGE = 0.05
GAP = 600


def seconds(m):
    h, mm, ss = m.groups()
    return int(h or 0) * 3600 + int(mm) * 60 + int(ss)


def parse(text):
    """(front matter dict, body) of a transcript: the FIELDS, then all of RECIPE or none; else (None, text)."""
    lines = text.split("\n")
    if not lines or lines[0] != "---":
        return None, text
    for keys in (FIELDS, FIELDS + RECIPE):
        end = len(keys) + 1
        if len(lines) <= end or lines[end] != "---":
            continue
        out = {}
        for key, line in zip(keys, lines[1:end]):
            if not line.startswith(key + ": "):
                return None, text
            try:
                value = json.loads(line[len(key) + 2:])
            except ValueError:
                return None, text
            if not isinstance(value, str):
                return None, text
            out[key] = value
        return out, "\n".join(lines[end + 1:])
    return None, text


def duration_seconds(value):
    m = DURATION.match(value)
    return seconds(m) if m else None


def repeated(body):
    """True when some passage of PASSAGE characters (white space collapsed) occurs more than MAX_OCCURRENCES times."""
    text = " ".join(body.split())
    n = len(text) - PASSAGE + 1
    if n <= MAX_OCCURRENCES:
        return False
    seen = {}
    for i in range(n):
        h = hash(text[i:i + PASSAGE])
        seen[h] = seen.get(h, 0) + 1
    suspects = {h for h, c in seen.items() if c > MAX_OCCURRENCES}
    if not suspects:
        return False
    exact = {}
    for i in range(n):
        piece = text[i:i + PASSAGE]
        if hash(piece) in suspects:
            exact[piece] = exact.get(piece, 0) + 1
            if exact[piece] > MAX_OCCURRENCES:
                return True
    return False


def failed_checks(fm, body):
    """The names of the checks a multimodal transcript fails."""
    out = []
    stamps = [seconds(m) for m in STAMP.finditer(body)]
    if any(b < a for a, b in zip(stamps, stamps[1:])):
        out.append("timestamps")
    total = duration_seconds(fm["duration"])
    if total is not None:
        try:
            covered = float(fm["covered_seconds"])
        except ValueError:
            covered = None
        if covered is None or not covered >= COVER * total:
            out.append("covered")
        if not stamps or abs(stamps[-1] - total) > EDGE * total:
            out.append("last_timestamp")
    if repeated(body):
        out.append("repeat")
    blocks = sorted(seconds(m) for m in VISUAL.finditer(body))
    end = total if total is not None else max(stamps + blocks + [0])
    marks = [0] + blocks + [end]
    if not blocks or any(b - a > GAP for a, b in zip(marks, marks[1:])):
        out.append("visual")
    return out


def kind(fm):
    if fm["captions"] != "gemini-vertex":
        return "captions"
    return "multimodal" if all(k in fm for k in RECIPE) else "legacy"


def check(root):
    """The report of the tree at root: counts and the failures as (path, check)."""
    counts = {"files": 0, "captions": 0, "legacy": 0, "multimodal": 0}
    failures = []
    base = root / "youtube"
    paths = sorted(p for p in base.glob("*/*.md") if p.is_file() and NAME.match(p.name)) if base.is_dir() else []
    for p in paths:
        rel = p.relative_to(root).as_posix()
        counts["files"] += 1
        try:
            fm, body = parse(p.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            fm, body = None, ""
        if fm is None:
            failures.append((rel, "front_matter"))
            continue
        k = kind(fm)
        counts[k] += 1
        if k == "multimodal":
            failures.extend((rel, c) for c in failed_checks(fm, body))
    return counts, failures


def summary(counts, failures):
    return (f"transcripts: {counts['files']} files, {counts['captions']} captions, {counts['legacy']} legacy, "
            f"{counts['multimodal']} multimodal, {len({p for p, _ in failures})} failing")


def main(argv):
    as_json = "--json" in argv
    args = [a for a in argv if a != "--json"]
    if len(args) > 1 or any(a.startswith("-") for a in args):
        sys.stderr.write("usage: python3 -I -B ci/check_transcripts.py [<root>] [--json]\n")
        return 2
    root = pathlib.Path(args[0]) if args else ROOT
    counts, failures = check(root)
    failing = len({p for p, _ in failures})
    if as_json:
        print(json.dumps({**counts, "failing": failing,
                          "failures": [{"path": p, "check": c} for p, c in failures]}, sort_keys=True))
    else:
        for p, c in failures:
            print(f"{p} {c}")
        print(summary(counts, failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
