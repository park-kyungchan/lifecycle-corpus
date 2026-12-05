Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/sensitive-data-scanner

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/sensitive-data-scanner/best-practices.md · Documentation | Sensitive Data Scanner > Best practices (formerly Foundry Inference) · copied 2026-12-05 · 62 lines
  - 13 Optimizing compute · 18 › (A) Optimize the number of datasets scanned: · 26 › (B) Optimize the match condition applied to each scan · 35 Markings · 42 Permission Model in Sensitive Data Scanner
- palantir/docs/foundry/sensitive-data-scanner/core-concepts.md · Documentation | Sensitive Data Scanner > Core concepts (formerly Foundry Inference) · copied 2026-12-05 · 41 lines
  - 13 Match conditions · 25 Match actions · 35 One-time scans · 39 Recurring scans
- palantir/docs/foundry/sensitive-data-scanner/create-a-sensitive-data-scan.md · Documentation | Sensitive Data Scanner > Create a sensitive data scan (formerly Foundry Inference) · copied 2026-12-05 · 159 lines
  - 18 Selecting resources to scan · 20 › Resource types · 26 › Included datasets and folders · 32 › Excluded datasets and folders · 40 › Scan strategy · 82 › Included and excluded Markings · 88 Selecting match conditions · 96 Selecting match actions · 115 Review and run · 127 Applying additional match actions · 143 Reversing match actions
- palantir/docs/foundry/sensitive-data-scanner/create-match-actions.md · Documentation | Sensitive Data Scanner > Create match actions (formerly Foundry Inference) · copied 2026-12-05 · 98 lines
  - 34 Create an “Apply Markings” Match Action · 44 Create a “Create Issues” Match Action · 60 Create an "Obfuscate Data" Match Action · 89 › Obfuscation modes
- palantir/docs/foundry/sensitive-data-scanner/create-match-conditions.md · Documentation | Sensitive Data Scanner > Create match conditions (formerly Foundry Inference) · copied 2026-12-05 · 87 lines
  - 13 Built-in match conditions · 21 Create custom match conditions · 40 › Create a regex match condition · 64 › Create a language model match condition · 81 › Create an overlap match condition
- palantir/docs/foundry/sensitive-data-scanner/media-set-scanning.md · Documentation | Sensitive Data Scanner > Media set scanning (formerly Foundry Inference) · copied 2026-12-05 · 67 lines
  - 22 Text extraction limitations · 32 Inspect media set scanning results · 48 Optimize SDS performance · 55 Incremental Scans
- palantir/docs/foundry/sensitive-data-scanner/overview.md · Documentation | Sensitive Data Scanner > Overview (formerly Foundry Inference) · copied 2026-12-05 · 28 lines
