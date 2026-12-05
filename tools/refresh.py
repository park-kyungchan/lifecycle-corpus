"""Replace a copy of the root palantir/ by a refreshed copy, keeping the one replaced (specs/palantir.md R56).

  python3 -I -B tools/refresh.py <path> <new-file> [--date YYYY-MM-DD]

<path> is a copy, a file of class documentation or writing with a manifest record, from the corpus root;
<new-file> holds the bytes of its refresh. When they differ from the copy's, the tool

- moves the copy to palantir/raw/superseded/<path under palantir/>@<the first 12 digits of its sha256>
  (its extension kept), with a manifest record of class raw (source, copied and title kept);
- writes the new bytes at <path>; its record gets their sha256, `copied` the date (today by default)
  and the old sha256 appended to `former_sha`;
- appends {path, old_sha, new_sha, date} to palantir/index/changes.jsonl (in its order, R8), and gives
  the manifest's record of changes.jsonl its sha256.

It prints `refresh: <path> <old sha12> -> <new sha12>`, or `refresh: <path> unchanged`. Then:
`python3 -I -B tools/rebase.py` (routes whose quote moved), re-confirm what it lists, and
`python3 -I -B ci/check_palantir.py --render`.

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


def checker(root):
    spec = importlib.util.spec_from_file_location("check_palantir", root / "ci" / "check_palantir.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dump(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def refresh(root, path, data, date):
    cp = checker(root)
    rows = [json.loads(line) for line in (root / cp.MANIFEST).read_text(encoding="utf-8").splitlines()]
    rec = next((r for r in rows if r.get("path") == path), None)
    if rec is None or cp.class_of(path) not in ("documentation", "writing") or not (root / path).is_file():
        raise SystemExit(f"refresh: {path} is no copy with a manifest record")
    old = (root / path).read_bytes()
    old_sha, new_sha = hashlib.sha256(old).hexdigest(), hashlib.sha256(data).hexdigest()
    if old_sha == new_sha:
        return f"refresh: {path} unchanged"
    kept = cp.superseded_path(path, old_sha)
    (root / kept).parent.mkdir(parents=True, exist_ok=True)
    (root / kept).write_bytes(old)
    (root / path).write_bytes(data)
    rows = [r for r in rows if r.get("path") != kept]
    rows.append({"path": kept, "sha256": old_sha, "class": "raw", "source": rec.get("source"),
                 "copied": rec.get("copied"), "title": rec.get("title"), "former": []})
    rec["sha256"] = new_sha
    rec["copied"] = date
    rec["former_sha"] = [s for s in rec.get("former_sha") or [] if s != old_sha] + [old_sha]
    changes = root / cp.CHANGES
    log = [json.loads(line) for line in changes.read_text(encoding="utf-8").splitlines()] if changes.is_file() else []
    log.append({"path": path, "old_sha": old_sha, "new_sha": new_sha, "date": date})
    log.sort(key=lambda c: (c["date"], c["path"], c["old_sha"]))
    changes.write_text(dump(log), encoding="utf-8")
    sha = hashlib.sha256(changes.read_bytes()).hexdigest()
    rows = [r for r in rows if r.get("path") != cp.CHANGES]
    rows.append({"path": cp.CHANGES, "sha256": sha, "class": "index", "source": None, "copied": None,
                 "title": None, "former": []})
    rows.sort(key=lambda r: r["path"].encode("utf-8"))
    (root / cp.MANIFEST).write_text(dump(rows), encoding="utf-8")
    return f"refresh: {path} {old_sha[:12]} -> {new_sha[:12]}"


def main(argv, root=ROOT):
    date = datetime.date.today().isoformat()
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
    print(refresh(root, argv[0], pathlib.Path(argv[1]).read_bytes(), date))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
