"""Check the root official/ of this corpus against specs/official.md.

  python3 -I -B ci/check_official.py    one line `<code>@<path>[:<line>]` per refusal, then a summary

The tree checked is the directory that holds this file's ci/. While official/README.md does not
exist, nothing is checked: the program prints `official: no root` and exits 0. Otherwise every row of
the table of official/README.md names a file under official/<vendor>/ whose bytes and sha256 are the
row's, every file under official/ but the README is a row, and the rows are sorted by file.
Python 3, standard library only; opens no network.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = "official/README.md"
HEADER = "| Vendor | File | Source URL | Fetched (UTC) | Bytes | sha256 |"
SEPARATOR = re.compile(r"\|( *-{3,} *\|){6}\Z")
VENDOR = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FILE = re.compile(r"\x60(official/[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+)\x60\Z")
URL = re.compile(r"https://[^\s|<>\x60]+\Z")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")
BYTES = re.compile(r"(?:0|[1-9][0-9]*)\Z")
HEX = re.compile(r"[0-9a-f]{64}\Z")


class Row:
    """One row of the table: its line in the README and its six cells."""

    def __init__(self, line, vendor, path, url, fetched, size, sha256):
        self.line, self.vendor, self.path, self.url = line, vendor, path, url
        self.fetched, self.size, self.sha256 = fetched, size, sha256

    def render(self):
        return f"| {self.vendor} | \x60{self.path}\x60 | {self.url} | {self.fetched} | {self.size} | {self.sha256} |"


def parse(text):
    """The rows of the README's table and the refusals of its form, as (rows, [(code, line)])."""
    lines = text.splitlines()
    faults, rows = [], []
    try:
        at = lines.index(HEADER)
    except ValueError:
        return rows, [("table_missing", None)]
    if at + 1 >= len(lines) or not SEPARATOR.match(lines[at + 1]):
        return rows, [("table_missing", at + 1)]
    for n in range(at + 2, len(lines)):
        line = lines[n]
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = FILE.match(cells[1]) if len(cells) == 6 else None
        ok = (m is not None and VENDOR.match(cells[0]) and URL.match(cells[2]) and DATE.match(cells[3])
              and BYTES.match(cells[4]) and HEX.match(cells[5]))
        path = m.group(1) if m else ""
        parts = path.split("/")
        if not ok or parts[1] != cells[0] or ".." in parts or "." in parts or path == README:
            faults.append(("row_invalid", n + 1))
            continue
        rows.append(Row(n + 1, cells[0], path, cells[2], cells[3], int(cells[4]), cells[5]))
    return rows, faults


def check(root):
    """The refusals of the tree at root, as lines `<code>@<path>[:<line>]`, and the count of its files."""
    readme = root / README
    rows, faults = parse(readme.read_text(encoding="utf-8"))
    out = [f"{code}@{README}" + (f":{line}" if line else "") for code, line in faults]
    seen = set()
    for before, row in zip([None] + rows, rows):
        if row.path in seen:
            out.append(f"row_duplicate@{README}:{row.line}")
            continue
        seen.add(row.path)
        if before is not None and row.path.encode() <= before.path.encode():
            out.append(f"rows_unsorted@{README}:{row.line}")
        f = root / row.path
        if not f.is_file():
            out.append(f"file_missing@{row.path}")
            continue
        data = f.read_bytes()
        if len(data) != row.size:
            out.append(f"bytes_mismatch@{row.path}")
        if hashlib.sha256(data).hexdigest() != row.sha256:
            out.append(f"sha256_mismatch@{row.path}")
    files = sorted(p.relative_to(root).as_posix() for p in (root / "official").rglob("*") if p.is_file())
    for rel in files:
        if rel != README and rel not in seen:
            out.append(f"file_unlisted@{rel}")
    return out, len(files)


def main(argv):
    if argv:
        sys.stderr.write("usage: python3 -I -B ci/check_official.py\n")
        return 2
    if not (ROOT / README).is_file():
        print("official: no root")
        return 0
    refusals, files = check(ROOT)
    for line in refusals:
        print(line)
    print(f"official: {files} files, {len(refusals)} errors")
    return 1 if refusals else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
