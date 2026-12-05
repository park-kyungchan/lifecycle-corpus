"""Refetch every file of the table of official/README.md and rewrite the file and its row.

  python3 -I -B tools/refresh_official.py

For each row, in the table's order: fetch the row's source URL (redirects followed), then
  - refuse the body, keep the file and the row, and report `failed <file>: <reason>`, when the fetch
    fails, the body is empty, the body is an HTML page (a Content-Type text/html, or a body whose first
    characters open an HTML document), or the file is `.json` and the body is not JSON;
  - else, when the body equals the file's bytes, report `unchanged <file>` and keep the row (its date is
    the date these bytes were first fetched);
  - else write the body to the file, write the row's date (today, UTC), bytes and sha256, and the URL the
    redirects ended at, and report `changed <file> <old bytes> -> <new bytes>` (`moved <old> -> <new>` too
    when the URL changed).
The README and, when SHA256SUMS exists, its lines of the files rewritten are written last. The last line
is `refresh: <c> changed, <u> unchanged, <f> failed`; exit 1 when one failed, else 0. Python 3, standard
library only; it sends no cookie, credential or account, and fetches no URL but the rows'.
"""
import datetime
import hashlib
import http.client
import importlib.util
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("check_official", ROOT / "ci" / "check_official.py")
check_official = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_official)

AGENT = "reference-docs-refresh/1 (python urllib)"
TIMEOUT = 60
HTML_START = re.compile(rb"\A(?:\xef\xbb\xbf)?\s*(?:<!doctype\s+html|<html[\s>]|<head[\s>]|<body[\s>])", re.I)


def fetch(url):
    """The body, the Content-Type and the final URL of a GET of url; raises OSError on a failure."""
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/plain, text/markdown, application/json, */*;q=0.1"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read(), r.headers.get("Content-Type", ""), r.geturl()


def refusal(path, body, content_type):
    """Why the body may not replace the file, or None."""
    if not body.strip():
        return "empty body"
    if content_type.split(";")[0].strip().lower() == "text/html" or HTML_START.match(body[:512]):
        return "an HTML page, not the document"
    if path.endswith(".json"):
        try:
            json.loads(body.decode("utf-8"))
        except ValueError:
            return "not JSON"
    return None


def update_sums(root, written):
    """Rewrite the lines of SHA256SUMS of the files written, adding a missing one, sorted by path."""
    sums = root / "SHA256SUMS"
    if not sums.is_file() or not written:
        return
    lines = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        lines[name] = digest
    for rel in written:
        lines[rel] = hashlib.sha256((root / rel).read_bytes()).hexdigest()
    sums.write_text("".join(f"{lines[n]}  {n}\n" for n in sorted(lines, key=lambda n: n.encode())), encoding="utf-8")


def refresh(root, get=fetch, today=None):
    """Refresh the tree at root; the report lines and the count of failures."""
    today = today or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    readme = root / check_official.README
    text = readme.read_text(encoding="utf-8")
    rows, faults = check_official.parse(text)
    if faults:
        return [f"failed {check_official.README}: the table does not parse ({faults[0][0]})"], 1
    lines = text.split("\n")
    report, written, counts = [], [], {"changed": 0, "unchanged": 0, "failed": 0}
    for row in rows:
        f = root / row.path
        try:
            body, content_type, final = get(row.url)
        except (OSError, ValueError, http.client.HTTPException) as e:
            report.append(f"failed {row.path}: {type(e).__name__}: {e}")
            counts["failed"] += 1
            continue
        why = refusal(row.path, body, content_type)
        if why:
            report.append(f"failed {row.path}: {why}")
            counts["failed"] += 1
            continue
        old = f.read_bytes() if f.is_file() else None
        if old == body:
            report.append(f"unchanged {row.path}")
            counts["unchanged"] += 1
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(body)
        written.append(row.path)
        report.append(f"changed {row.path} {len(old) if old is not None else 'none'} -> {len(body)}")
        if final and final != row.url:
            report.append(f"moved {row.url} -> {final}")
            row.url = final
        row.fetched, row.size, row.sha256 = today, len(body), hashlib.sha256(body).hexdigest()
        lines[row.line - 1] = row.render()
        counts["changed"] += 1
    if written:
        readme.write_text("\n".join(lines), encoding="utf-8")
        update_sums(root, written + [check_official.README])
    report.append(f"refresh: {counts['changed']} changed, {counts['unchanged']} unchanged, {counts['failed']} failed")
    return report, counts["failed"]


def main(argv):
    if argv:
        sys.stderr.write("usage: python3 -I -B tools/refresh_official.py\n")
        return 2
    report, failed = refresh(ROOT)
    print("\n".join(report))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
