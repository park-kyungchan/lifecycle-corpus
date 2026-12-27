"""Validate a Palantir talk session file against its raw transcript.

  python3 -I -B tools/talk_validate.py <session-md> <raw-transcript>

Checks: required front-matter keys, exact section headings (including `## Corrections log`),
monotonic transcript timestamps, and transcript word ratio >= 0.90 of the raw transcript.
Prints one JSON object and exits 0 when ok, 1 when invalid, 2 on bad usage.
Python 3, standard library only.
"""
import json
import pathlib
import re
import sys

REQUIRED_FM = (
    "event", "index", "video_id", "title", "url", "duration", "session_type",
    "speakers", "products", "organizations", "summary", "keywords", "source", "corrections",
)
REQUIRED_SECTIONS = ("## TL;DR", "## Outline", "## Transcript", "## Key facts", "## Corrections log")
MIN_RATIO = 0.90


def validate(session_text, raw_text):
    m = re.match(r"^---\n(.*?)\n---\n", session_text, re.S)
    fm = m.group(1) if m else ""
    fm_ok = bool(m) and all(re.search(rf"^{k}:", fm, re.M) for k in REQUIRED_FM)
    secs_ok = all(re.search(rf"^{re.escape(s)}$", session_text, re.M) for s in REQUIRED_SECTIONS)
    tr = ""
    if secs_ok:
        after_tr = re.split(r"^## Transcript$", session_text, maxsplit=1, flags=re.M)[1]
        tr = re.split(r"^## Key facts$", after_tr, maxsplit=1, flags=re.M)[0]
    srcw = len(re.sub(r"\[\d+:\d\d(?::\d\d)?\]", "", raw_text).split())
    trw = len(
        re.sub(
            r"\[\d+:\d\d(?::\d\d)?(?:-\d+:\d\d(?::\d\d)?)?\]|\*\*[^*]+:\*\*|^###.*$",
            "", tr, flags=re.M,
        ).split()
    )
    stamps = re.findall(r"^\[(\d+(?::\d+){1,2})\]", tr, re.M)
    secs = [sum(int(p) * 60 ** i for i, p in enumerate(reversed(x.split(":")))) for x in stamps]
    mono = all(a <= b for a, b in zip(secs, secs[1:]))
    ratio = trw / max(srcw, 1)
    ok = fm_ok and secs_ok and mono and ratio >= MIN_RATIO
    return {
        "ok": ok,
        "fm": fm_ok,
        "sections": secs_ok,
        "mono": mono,
        "ratio": round(ratio, 3),
        "src_words": srcw,
        "tr_words": trw,
    }


def main(argv=None):
    args = sys.argv[1:] if argv is None else list(argv)
    if len(args) != 2:
        sys.stderr.write("usage: python3 -I -B tools/talk_validate.py <session-md> <raw-transcript>\n")
        return 2
    res = validate(
        pathlib.Path(args[0]).read_text(encoding="utf-8"),
        pathlib.Path(args[1]).read_text(encoding="utf-8"),
    )
    print(json.dumps(res))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
