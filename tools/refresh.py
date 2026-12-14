"""Replace a copy of the root palantir/ or anthropic/ by a refreshed copy, keeping the one replaced
(specs/palantir.md R56; for anthropic/, specs/anthropic.md R6 and specs/refresh.md).

  python3 -I -B tools/refresh.py [--root palantir|anthropic] <path> <new-file> [--date YYYY-MM-DD]
                                 [--source-sha256 <hex>]

The root is palantir by default. <path> is a copy, a file of class documentation or writing with a
manifest record, from the corpus root; <new-file> holds the bytes of its refresh. When they differ from
the copy's, the tool

- moves the copy to <root>/raw/superseded/<path under the root>@<the first 12 digits of its sha256>
  (its extension kept), with a manifest record of class raw (source, copied and title kept);
- writes the new bytes at <path>; its record gets their sha256, `copied` the date (today by default)
  and the old sha256 appended to `former_sha`;
- appends {path, old_sha, new_sha, date} to <root>/index/changes.jsonl (in its order, R8), with kind
  when it is known (specs/palantir.md R62): `publisher` when the sha256 of the source the new bytes were
  converted from (--source-sha256) differs from the one the root's fetch log of the replaced copy
  records (<root>/raw/fetch-logs/refresh-<its copied date>-<source>.jsonl, the record whose copy is
  <path>), `rendition` when they are equal, no kind without either; and gives the manifest's record of
  changes.jsonl its sha256.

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


def logged_source_sha(base, root, rec, path):
    """The sha256 of the source the copy at path was converted from, as the fetch log of the refresh that
    made it records: <root>/raw/fetch-logs/refresh-<the record's copied date>-<source>.jsonl, its record
    whose copy is path and state ok; None when no such log records one."""
    copied = rec.get("copied")
    logs = base / root / "raw" / "fetch-logs"
    if not isinstance(copied, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", copied) or not logs.is_dir():
        return None
    found = None
    for f in sorted(logs.glob(f"refresh-{copied}-*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if (isinstance(r, dict) and r.get("copy") == path and r.get("state") == "ok"
                    and isinstance(r.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", r["sha256"])):
                found = r["sha256"]
    return found


def change_kind(base, root, rec, path, source_sha256):
    """publisher, rendition or None (specs/palantir.md R62)."""
    old = logged_source_sha(base, root, rec, path) if source_sha256 else None
    if old is None:
        return None
    return "rendition" if old == source_sha256 else "publisher"


def refresh(base, path, data, date, root="palantir", source_sha256=None, source=None):
    """Replace the copy at path by data. source_sha256: the sha256 of the source data was converted
    from (the kind of the change). source: the publisher's URL of the copy now, when a refresh writes
    another one on its record; the record then keeps its item (the key it had, given or computed,
    specs/refresh.md R21)."""
    cp = checker(base, root)
    rows = [json.loads(line) for line in (base / cp.MANIFEST).read_text(encoding="utf-8").splitlines()]
    rec = next((r for r in rows if r.get("path") == path), None)
    if rec is None or cp.class_of(path) not in ("documentation", "writing") or not (base / path).is_file():
        raise SystemExit(f"refresh: {path} is no copy with a manifest record")
    old = (base / path).read_bytes()
    old_sha, new_sha = hashlib.sha256(old).hexdigest(), hashlib.sha256(data).hexdigest()
    if old_sha == new_sha:
        return f"refresh: {path} unchanged"
    kind = change_kind(base, root, rec, path, source_sha256)
    kept = cp.superseded_path(path, old_sha)
    (base / kept).parent.mkdir(parents=True, exist_ok=True)
    (base / kept).write_bytes(old)
    (base / path).write_bytes(data)
    rows = [r for r in rows if r.get("path") != kept]
    rows.append({"path": kept, "sha256": old_sha, "class": "raw", "source": rec.get("source"),
                 "copied": rec.get("copied"), "title": rec.get("title"), "former": []})
    if source is not None and source != rec.get("source"):
        rec["item"] = cp.item_key(rec)
        rec["source"] = source
    rec["sha256"] = new_sha
    rec["copied"] = date
    rec["former_sha"] = [s for s in rec.get("former_sha") or [] if s != old_sha] + [old_sha]
    changes = base / cp.CHANGES
    log = [json.loads(line) for line in changes.read_text(encoding="utf-8").splitlines()] if changes.is_file() else []
    row = {"path": path, "old_sha": old_sha, "new_sha": new_sha, "date": date}
    if kind is not None:
        row["kind"] = kind
    log.append(row)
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
    source_sha256 = None
    if "--source-sha256" in argv:
        i = argv.index("--source-sha256")
        source_sha256 = argv[i + 1] if i + 1 < len(argv) else ""
        del argv[i:i + 2]
        if not re.fullmatch(r"[0-9a-f]{64}", source_sha256):
            print("refresh: --source-sha256 takes a sha256 of 64 lower-case hexadecimal digits", file=sys.stderr)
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
    print(refresh(base, argv[0], pathlib.Path(argv[1]).read_bytes(), date, root, source_sha256=source_sha256))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
