Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/widgetry/; do not edit it by hand.

# Docs map: widgetry/api

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names. API endpoint pages are listed by title and path only: each
  holds its description lines and ends with a line naming the raw file of its JSON body (palantir/raw/api-json/, never cited).

- palantir/docs/widgetry/api/v2/get-crate.md · Get Crate · copied 2026-02-01 · 10 lines
