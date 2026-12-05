Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/microsoft-excel

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/microsoft-excel/transforms-excel-parser.md · Documentation | Microsoft Excel > Transforms Excel Parser · copied 2026-12-05 · 458 lines
  - 26 Setup · 28 › 1. Confirm availability of transforms-excel-parser-bundle and add it as a backing repository · 48 › 2. Add dependency to build.gradle · 56 API documentation · 61 Known issues and caveats · 63 › Supported file types · 76 › Code Assist preview instability · 87 › Memory requirements · 98 Usage examples · 100 › Simple tabular Excel files
  - 157 › Tabular Excel files with complex, multi-row headers · 212 › Excel files with forms · 290 › Incremental processing with multiple outputs · 363 › Custom interface implementations
