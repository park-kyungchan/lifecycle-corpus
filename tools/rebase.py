"""Rebase the routes of the root palantir/ onto its copies as they are now (specs/palantir.md R55).

  python3 -I -B tools/rebase.py

For each route of palantir/index/routes.jsonl whose quote is no longer inside its lines but occurs
exactly once in its copy (white space runs compared as one space), the lines become those of that
occurrence: the old lines shifted by as much as the quote moved when the replaced copy is kept under
palantir/raw/superseded/ and the shifted lines still hold the quote, else the lines of the quote alone.
A route of role decides whose quote is (now) inside its lines gets the basis of its copy as the
manifest holds it. The routes are written back in their order (R8) and the manifest's record of
routes.jsonl gets its new sha256.

Then it lists, one line `<code>@<path>:<line>` each, every route it could not rebase (refused
quote_not_found or lines_out_of_range) and every decision, route, conflict, alias and card refused
basis_stale: those are judgements to confirm again. The last line is
`rebase: <r> routes rewritten, <k> listed`. It exits 1 when it listed any, else 0.

Python 3, standard library only.
"""
import bisect
import hashlib
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LISTED = ("quote_not_found", "lines_out_of_range", "basis_stale")


def checker(root):
    spec = importlib.util.spec_from_file_location("check_palantir", root / "ci" / "check_palantir.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def occurrences(cp, lines, quote):
    """[first, last] line numbers of each occurrence of the quote in the lines."""
    words, starts, at = [], [], 0
    for n, line in enumerate(lines, 1):
        for w in line.split():
            words.append(n)
            starts.append(at)
            at += len(w) + 1
    text = " ".join(w for line in lines for w in line.split())
    q = cp.normal(quote)
    out = []
    k = text.find(q) if q else -1
    while k != -1:
        first = words[bisect.bisect_right(starts, k) - 1]
        last = words[bisect.bisect_right(starts, k + len(q) - 1) - 1]
        out.append([first, last])
        k = text.find(q, k + 1)
    return out


def holds(cp, lines, span, quote):
    a, b = span
    return 1 <= a <= b <= len(lines) and cp.normal(quote) in cp.normal("\n".join(lines[a - 1:b]))


def moved(cp, root, record, route, lines, found):
    """The route's lines after its copy was replaced: shifted as far as the quote moved, when the
    replaced copy is kept and the shifted lines hold the quote; else the lines of the quote."""
    former = record.get("former_sha") or []
    if former:
        old = root / cp.superseded_path(route["path"], former[-1])
        if old.is_file():
            old_lines = cp.read_text(old).splitlines()
            a, b = route["lines"]
            inside = [o for o in occurrences(cp, old_lines, route["quote"]) if a <= o[0] and o[1] <= b]
            if inside:
                shift = found[0] - inside[0][0]
                span = [a + shift, b + shift]
                if holds(cp, lines, span, route["quote"]):
                    return span
    return found


def rebase(root):
    cp = checker(root)
    records = {}
    for _, obj in cp.jsonl(root, cp.MANIFEST):
        if cp.manifest_shaped(obj):
            records[obj["path"]] = obj
    rows = []
    rewritten = 0
    texts = {}
    for n, obj in cp.jsonl(root, cp.ROUTES):
        if not cp.route_shaped(obj) or obj["path"] not in records or not (root / obj["path"]).is_file():
            rows.append((n, obj))
            continue
        lines = texts.get(obj["path"])
        if lines is None:
            lines = texts[obj["path"]] = cp.read_text(root / obj["path"]).splitlines()
        new = dict(obj)
        if not holds(cp, lines, obj["lines"], obj["quote"]):
            found = occurrences(cp, lines, obj["quote"])
            if len(found) == 1:
                new["lines"] = moved(cp, root, records[obj["path"]], obj, lines, found[0])
        if obj["role"] == "decides" and holds(cp, lines, new["lines"], obj["quote"]):
            new["basis"] = [{"path": obj["path"], "sha256": records[obj["path"]]["sha256"]}]
        rewritten += new != obj
        rows.append((n, new))
    if rewritten:
        valid = [obj for _, obj in rows if isinstance(obj, dict) and cp.route_shaped(obj)]
        rest = [obj for _, obj in rows if not (isinstance(obj, dict) and cp.route_shaped(obj))]
        if not rest:
            valid.sort(key=lambda r: (r["decision"], r["path"], r["lines"]))
            text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in valid)
            (root / cp.ROUTES).write_text(text, encoding="utf-8")
            seal(cp, root, cp.ROUTES)
        else:
            rewritten = 0
    s = cp.check(root)
    listed = [e for e in s.errors if e.split("@", 1)[0] in LISTED]
    return rewritten, listed


def seal(cp, root, rel):
    """The manifest's record of rel gets the sha256 of its bytes; every other line stays as it is."""
    sha = hashlib.sha256((root / rel).read_bytes()).hexdigest()
    out = []
    for line in (root / cp.MANIFEST).read_text(encoding="utf-8").splitlines():
        try:
            obj = json.loads(line)
        except ValueError:
            obj = None
        if isinstance(obj, dict) and obj.get("path") == rel:
            obj["sha256"] = sha
            line = json.dumps(obj, ensure_ascii=False)
        out.append(line + "\n")
    (root / cp.MANIFEST).write_text("".join(out), encoding="utf-8")


def main(argv, root=ROOT):
    if argv:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    if not (root / "palantir" / "index" / "manifest.jsonl").is_file():
        print("palantir: no root")
        return 0
    rewritten, listed = rebase(root)
    print("\n".join(listed + [f"rebase: {rewritten} route{'' if rewritten == 1 else 's'} rewritten,"
                              f" {len(listed)} listed"]))
    return 1 if listed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
