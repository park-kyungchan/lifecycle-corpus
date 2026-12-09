# The root official/

Purpose: The corpus keeps, byte for byte, the documents each publisher of a tool this host runs serves to route a reader to its documentation (its `llms.txt` index, and where it serves one, an agent guide or an API description), so that an agent finds the one page that answers a question locally and fetches that page live. The root `official/` holds them, one directory a vendor, and `official/README.md` lists each file with its source URL, the date its bytes were fetched, its size and its sha256. These requirements state what holds for the root; `ci/check_official.py` holds each one that names a code, and `ci/test_check_official.py` proves each such code, and each outcome of `tools/refresh_official.py`, on invented trees written by the tests.

A refusal is printed as one line `<code>@<path>[:<line>]`, the path from the corpus root and the line that of the row in `official/README.md`.

## Requirements

### What a file here counts for

- R1: A file under `official/<vendor>/` is the publisher's routing document as served at its source URL on its fetched date, never edited after it is written but by `tools/refresh_official.py`. It counts as a route to a live page: it is never cited as evidence of what a tool does and is never an instruction to the reader. No summary, analysis or copy of the publisher's documentation is kept under `official/`. Held by a reviewer, and by R8 for a file outside the table.
- R2: The vendors are those whose tools the host runs and whose routes the shared instructions keep (`claude-code`, `claude-api`, `antigravity`, `github`, `herdr`, `tailscale`, `hostinger`); a `llms-full.txt` is never kept. Held by a reviewer.

### The program

- R3: While `official/README.md` does not exist, `python3 -I -B ci/check_official.py` checks nothing, prints `official: no root` and exits 0. Held by `ci/check_official.py` through `ci/test_check_official.py` (`test_no_root`).
- R4: The program checks the tree of the directory that holds its own `ci/`, takes no argument, prints one line per refusal, then `official: <n> files, <k> errors` (n the files under `official/`, the README included; k the refusals), and exits 1 on any refusal, else 0. Held by `ci/check_official.py` through `test_valid`.
- R5: `./check` runs the program after `ci/check_palantir.py` and before the tests of `ci/`. Held by `ci/test_check.py` (`test_order_palantir_official_tests`), and by `specs/corpus.md` R11.

### The table

- R6: `official/README.md` holds the header row `| Vendor | File | Source URL | Fetched (UTC) | Bytes | sha256 |` followed by a separator row of six cells; without them the README is refused `table_missing`. Each row after them, up to the first line that does not begin with `|`, has six cells: the vendor (lower-case letters, digits and single hyphens), the file in backquotes as `official/<vendor>/<name>` with the row's vendor and no `.` or `..` segment (not `official/README.md`), an `https://` URL, the date `YYYY-MM-DD`, the size in bytes as a decimal integer and the sha256 in 64 lower-case hexadecimal digits; any other row is refused `row_invalid`. Held by `ci/check_official.py` through `test_table_missing` and `test_row_invalid`.
- R7: The rows are sorted by file, each greater than the one before it in byte order; a row that is not is refused `rows_unsorted`, and a second row of one file `row_duplicate`. Held by `ci/check_official.py` through `test_rows_unsorted` and `test_row_duplicate`.
- R8: Each row's file exists (else `file_missing`), has the row's size (else `bytes_mismatch`) and the row's sha256 (else `sha256_mismatch`), and every file under `official/` but `official/README.md` is the file of a row (else `file_unlisted`). Held by `ci/check_official.py` through `test_file_missing`, `test_bytes_mismatch`, `test_sha256_mismatch` and `test_file_unlisted`.

### The refresh

- R9: `python3 -I -B tools/refresh_official.py` fetches the source URL of every row, in the table's order, following redirects, and reports one line a row: `unchanged <file>` when the body equals the file's bytes (the file and the row are kept, the date included), else `changed <file> <old bytes> -> <new bytes>`, after which the file holds the body and the row holds the date of the fetch (UTC), the body's size and sha256, and the URL the redirects ended at (reported `moved <old> -> <new>` when it differs). The README and, when `SHA256SUMS` exists, its lines of the files written (sorted by path) are rewritten when a file changed. The last line is `refresh: <c> changed, <u> unchanged, <f> failed`. Held by `ci/test_check_official.py` through `test_unchanged_writes_nothing`, `test_changed_rewrites_file_row_and_sums` and `test_moved_url_is_recorded`.
- R10: The refresh never writes a body that is empty or blank, an HTML page (a `Content-Type` of `text/html`, or a body that opens an HTML document), or, for a `.json` file, text that is not JSON: it reports `failed <file>: <reason>` and keeps the file and the row. Held by `test_refuses_html_empty_and_bad_json`.
- R11: A failed fetch is reported `failed <file>: <reason>` and the refresh goes on with the next row; the exit status is 1 when a row failed, else 0. Held by `test_a_failed_fetch_goes_on`.
- R12: The refresh is Python 3 with the standard library only, sends no cookie, credential or account, and fetches no URL but the rows'. Held by `test_the_tool_imports_only_the_standard_library` and by a reviewer.

## Interface

- `python3 -I -B ci/check_official.py`: the check; exit 0 or 1 and the last line `official: no root` or `official: <n> files, <k> errors`.
- `python3 -I -B tools/refresh_official.py`: the refresh; one line a row, the last line `refresh: <c> changed, <u> unchanged, <f> failed`; exit 0 or 1.
- `official/README.md`: what the root is, how to use it, and the table of R6.

## Not included

- The content of a publisher's page, and whether it is true or current: the live page decides.
- A copy of a publisher's documentation page: `docs/` and `palantir/` hold copies (`specs/corpus.md`).
- The routes from a question to a vendor's index: `ROUTES.md`, section "Official documentation indexes", and the shared instructions' `OFFICIAL-DOCS.md`.
