Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/dataset-preview

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/dataset-preview/csv-parsing.md · Documentation | Dataset Preview > CSV parsing · copied 2026-12-05 · 87 lines
  - 15 Parsing in Foundry · 19 Configuration · 27 › TextDataFrameReader options · 70 › Spark CSV options
- palantir/docs/foundry/dataset-preview/dataset-preview-faq.md · Documentation | Dataset Preview > FAQ · copied 2026-12-05 · 172 lines
  - 21 CSV fails to parse due to unmatched quote character · 48 Dataset fails to parse because some underlying CSVs have more columns · 161 Why does my downloaded dataset look strange when I open it in Microsoft Excel?
- palantir/docs/foundry/dataset-preview/overview.md · Documentation | Dataset Preview > Overview · copied 2026-12-05 · 140 lines
  - 17 1. Dataset header · 21 2. Information panel · 29 3. Tab views · 31 › Preview · 35 › History · 51 › Details · 67 › Stream (only for streaming datasets) · 73 › Metrics (only for streaming datasets) · 87 › Health · 95 › Compare · 105 4. Preview table · 126 › Upload files manually · 138 5. Actions
- palantir/docs/foundry/dataset-preview/time-travel.md · Documentation | Dataset Preview > Time Travel · copied 2026-12-05 · 73 lines
  - 19 Open Time Travel · 25 Explore a single version · 31 View changes across a time range · 47 Follow a SQL query through time · 53 Find when data changed
