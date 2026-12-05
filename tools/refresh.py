"""Replace a copy of the root palantir/ or anthropic/ by a refreshed copy, keeping the one replaced
(specs/palantir.md R56; for anthropic/, specs/anthropic.md R6 and specs/refresh.md).

  python3 -I -B tools/refresh.py [--root palantir|anthropic] <path> <new-file> [--date YYYY-MM-DD]

The root is palantir by default. <path> is a copy, a file of class documentation or writing with a
manifest record, from the corpus root; <new-file> holds the bytes of its refresh. When they differ from
the copy's, the tool

- moves the copy to <root>/raw/superseded/<path under the root>@<the first 12 digits of its sha256>
  (its extension kept), with a manifest record of class raw (source, copied and title kept);
- writes the new bytes at <path>; its record gets their sha256, `copied` the date (today by default)
  and the old sha256 appended to `former_sha`;
- appends {path, old_sha, new_sha, date} to <root>/index/changes.jsonl (in its order, R8), and gives
  the manifest's record of changes.jsonl its sha256.

It prints `refresh: <path> <old sha12> -> <new sha12>`, or `refresh: <path> unchanged`. Then:
`python3 -I -B tools/rebase.py` (routes whose quote moved), re-confirm what it lists, and
`python3 -I -B ci/check_palantir.py --render` (or ci/check_anthropic.py).

Python 3, standard library only.
"""
import datetime
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROOTS = {"palantir": "check_palantir.py", "anthropic": "check_anthropic.py"}


def checker(base, root="palantir"):
    """The engine of ci/check_palantir.py bound to the root: for palantir the module itself, for
    anthropic the instance ci/check_anthropic.py binds (its E)."""
    spec = importlib.util.spec_from_file_location(f"check_{root}_for_refresh", base / "ci" / ROOTS[root])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module if root == "palantir" else module.E


def dump(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def refresh(base, path, data, date, root="palantir"):
    cp = checker(base, root)
    rows = [json.loads(line) for line in (base / cp.MANIFEST).read_text(encoding="utf-8").splitlines()]
    rec = next((r for r in rows if r.get("path") == path), None)
    if rec is None or cp.class_of(path) not in ("documentation", "writing") or not (base / path).is_file():
        raise SystemExit(f"refresh: {path} is no copy with a manifest record")
    old = (base / path).read_bytes()
    old_sha, new_sha = hashlib.sha256(old).hexdigest(), hashlib.sha256(data).hexdigest()
    if old_sha == new_sha:
        return f"refresh: {path} unchanged"
    kept = cp.superseded_path(path, old_sha)
    (base / kept).parent.mkdir(parents=True, exist_ok=True)
    (base / kept).write_bytes(old)
    (base / path).write_bytes(data)
    rows = [r for r in rows if r.get("path") != kept]
    rows.append({"path": kept, "sha256": old_sha, "class": "raw", "source": rec.get("source"),
                 "copied": rec.get("copied"), "title": rec.get("title"), "former": []})
    rec["sha256"] = new_sha
    rec["copied"] = date
    rec["former_sha"] = [s for s in rec.get("former_sha") or [] if s != old_sha] + [old_sha]
    changes = base / cp.CHANGES
    log = [json.loads(line) for line in changes.read_text(encoding="utf-8").splitlines()] if changes.is_file() else []
    log.append({"path": path, "old_sha": old_sha, "new_sha": new_sha, "date": date})
    log.sort(key=lambda c: (c["date"], c["path"], c["old_sha"]))
    changes.write_text(dump(log), encoding="utf-8")
    sha = hashlib.sha256(changes.read_bytes()).hexdigest()
    rows = [r for r in rows if r.get("path") != cp.CHANGES]
    rows.append({"path": cp.CHANGES, "sha256": sha, "class": "index", "source": None, "copied": None,
                 "title": None, "former": []})
    rows.sort(key=lambda r: r["path"].encode("utf-8"))
    (base / cp.MANIFEST).write_text(dump(rows), encoding="utf-8")
    return f"refresh: {path} {old_sha[:12]} -> {new_sha[:12]}"


def main(argv, base=ROOT):
    date = datetime.date.today().isoformat()
    root = "palantir"
    argv = list(argv)
    for i, a in enumerate(argv):
        if a.startswith("--root="):
            root = a.split("=", 1)[1]
            del argv[i]
            break
        if a == "--root" and i + 1 < len(argv):
            root = argv[i + 1]
            del argv[i:i + 2]
            break
    if root not in ROOTS:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    if len(argv) == 4 and argv[2] == "--date":
        date = argv[3]
        argv = argv[:2]
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        datetime.date.fromisoformat(date if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", date) else "")
    except ValueError:
        print(f"refresh: {date} is no date YYYY-MM-DD", file=sys.stderr)
        return 2
    print(refresh(base, argv[0], pathlib.Path(argv[1]).read_bytes(), date, root))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
