"""Check the root theory/ of this corpus against specs/theory.md.

  python3 -I -B ci/check_theory.py    one line `<code>@<path>[:<line>]` per refusal, then a summary

The tree checked is the directory that holds this file's ci/. While theory/README.md does not exist,
nothing is checked: the program prints `theory: no root` and exits 0. Otherwise every file under
theory/ is the README or a note `<slug>.md` whose front matter holds the fields of FIELDS, whose
headings are those of SECTIONS, whose length lies in LENGTH and which quotes no more than QUOTE words
at a time; and the table of the README holds one true row a note. Python 3, standard library only; no
network.
"""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = "theory/README.md"
FIELDS = ("title", "class", "author_model", "written", "reference", "reference_confirmed", "asked_by")
SECTIONS = ("## Claim", "## Concepts", "## Misconceptions it explains", "## On items of grade 3", "## Limits")
ITEMS = "## On items of grade 3"
LENGTH = (25, 45)
QUOTE = 8
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md\Z")
REFERENCE = re.compile(r"\S.* \((?:1[89]|20)[0-9]{2}\)\. \S.*\.\Z")
CONFIRMED = re.compile(r"named blind and alike by models of two families, ([0-9]{4}-[0-9]{2}-[0-9]{2})\Z")
QUESTION = re.compile(r"- Question ([0-9]+): \S")
QUOTED = re.compile(r'"([^"]*)"|\u201c([^\u201d]*)\u201d')
HEADER = "| File | Theory | Questions |"
SEPARATOR = "| --- | --- | --- |"
ROW = re.compile(r"\| \[([^\]|]+)\]\(([^)|]+)\) \| ([^|]+) \| ([0-9]+(?:, [0-9]+)*) \|\Z")


def is_date(s):
    try:
        return datetime.date.fromisoformat(s).isoformat() == s
    except ValueError:
        return False


def front_matter(lines):
    """The front matter as a dict of FIELDS, each once and in order, else None."""
    n = len(FIELDS)
    if len(lines) < n + 2 or lines[0] != "---" or lines[n + 1] != "---":
        return None
    out = {}
    for key, line in zip(FIELDS, lines[1:n + 1]):
        if not line.startswith(key + ": "):
            return None
        try:
            out[key] = json.loads(line[len(key) + 2:])
        except ValueError:
            return None
    return out


def fields_valid(fm):
    asked = fm["asked_by"]
    if not all(isinstance(fm[k], str) and fm[k].strip() for k in FIELDS[:-1]):
        return False
    confirmed = CONFIRMED.match(fm["reference_confirmed"])
    return (fm["class"] == "theory-note" and is_date(fm["written"]) and REFERENCE.match(fm["reference"]) is not None
            and confirmed is not None and is_date(confirmed.group(1))
            and isinstance(asked, list) and asked != [] and all(type(q) is int and q > 0 for q in asked)
            and asked == sorted(set(asked)))


def sections(lines):
    """[(heading line, [(line number, line)])] of the body, every line that begins with # a heading."""
    out = []
    for n, line in enumerate(lines, 1):
        if line.startswith("#"):
            out.append((line, []))
        elif out:
            out[-1][1].append((n, line))
    return out


def check_note(rel, text):
    """(refusals of one note, its front matter or None)."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    out = []
    if not LENGTH[0] <= len(lines) <= LENGTH[1]:
        out.append(f"length_invalid@{rel}")
    fm = front_matter(lines)
    if fm is None or not fields_valid(fm):
        return out + [f"front_matter_invalid@{rel}"], None
    start = len(FIELDS) + 2
    body = [""] * start + lines[start:]
    found = sections(body)
    if (tuple(h for h, _ in found) != SECTIONS or any(not any(x.strip() for _, x in held) for _, held in found)):
        out.append(f"sections_invalid@{rel}")
    else:
        asked = {int(m.group(1)) for _, x in dict(found)[ITEMS] for m in [QUESTION.match(x)] if m}
        if asked != set(fm["asked_by"]):
            out.append(f"questions_differ@{rel}")
    for n, line in enumerate(body, 1):
        if any(len((a or b).split()) > QUOTE for a, b in QUOTED.findall(line)):
            out.append(f"quotation_too_long@{rel}:{n}")
    return out, fm


def table(text):
    """The rows of the README's table as [(line number, file, theory, [questions])], and the bad line numbers."""
    lines = text.split("\n")
    if HEADER not in lines:
        return [], []
    at = lines.index(HEADER)
    if at + 1 >= len(lines) or lines[at + 1] != SEPARATOR:
        return [], [at + 1]
    rows, bad = [], []
    for n in range(at + 2, len(lines)):
        if not lines[n].startswith("|"):
            break
        m = ROW.match(lines[n])
        if m is None or m.group(1) != m.group(2):
            bad.append(n + 1)
            continue
        rows.append((n + 1, m.group(1), m.group(3), [int(q) for q in m.group(4).split(", ")]))
    return rows, bad


def check(root):
    """The refusals of the tree at root, as lines `<code>@<path>[:<line>]`, and the count of its notes."""
    out, notes = [], {}
    for rel in sorted(p.relative_to(root).as_posix() for p in (root / "theory").rglob("*") if not p.is_dir()):
        if rel == README:
            continue
        name = rel.split("/", 1)[1]
        if not NAME.match(name):
            out.append(f"file_unexpected@{rel}")
            continue
        refusals, fm = check_note(rel, (root / rel).read_text(encoding="utf-8"))
        out.extend(refusals)
        notes[name] = fm
    rows, bad = table((root / README).read_text(encoding="utf-8"))
    out.extend(f"row_invalid@{README}:{n}" for n in bad)
    seen = set()
    for n, name, theory, asked in rows:
        if name not in notes or name in seen:
            out.append(f"row_without_file@{README}:{n}")
            continue
        seen.add(name)
        fm = notes[name]
        if fm is not None and (theory, asked) != (fm["title"], fm["asked_by"]):
            out.append(f"row_differs@{README}:{n}")
    out.extend(f"row_missing@theory/{name}" for name in sorted(set(notes) - seen))
    return out, len(notes)


def main(argv):
    if argv:
        sys.stderr.write("usage: python3 -I -B ci/check_theory.py\n")
        return 2
    if not (ROOT / README).is_file():
        print("theory: no root")
        return 0
    refusals, notes = check(ROOT)
    for line in refusals:
        print(line)
    print(f"theory: {notes} notes, {len(refusals)} errors")
    return 1 if refusals else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
