Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/preparation

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/preparation/advanced-examples.md · Documentation | Preparation [Planned Deprecation] > Advanced examples · copied 2026-12-05 · 67 lines
  - 13 Write an expression · 17 Reuse a preparation on a different dataset · 35 Use multiple output dataset branches · 39 › Create a new branch · 46 › Save to a different branch · 56 › Switch the current branch · 62 › Restore a saved version
- palantir/docs/foundry/preparation/basic-examples.md · Documentation | Preparation [Planned Deprecation] > Basic examples · copied 2026-12-05 · 144 lines
  - 13 Remove leading and trailing whitespace · 21 Set empty strings to `null` · 27 Normalize multiple string columns at once · 34 Normalize values to uppercase · 42 Parse currency strings into a numeric column · 55 Nullify values that imply no data, e.g. N/A · 69 Normalize ZIP codes to five digits · 75 Rename all columns to snake case · 83 Rename many columns · 91 Delete null columns
  - 99 Remove rows with a null value · 109 Capture the row order of the original data · 125 Add row numbers (for small datasets only) · 138 Insert changes into the middle of the changelog
- palantir/docs/foundry/preparation/faq.md · Documentation | Preparation [Planned Deprecation] > FAQ · copied 2026-12-05 · 59 lines
  - 9 Data Preparation FAQ · 23 What is Preparation? · 31 Who should use Preparation? · 41 What can I do with Preparation? · 55 Can I change input dataset in Preparation?
- palantir/docs/foundry/preparation/getting-started.md · Documentation | Preparation [Planned Deprecation] > Getting started · copied 2026-12-05 · 44 lines
  - 17 Open a dataset for cleaning and preparation · 19 › From a dataset · 23 › From the Preparation screen · 27 Clean and prepare your data · 33 › Analyze in Contour while cleaning/preparing · 38 Save a cleaned or prepared copy of a dataset
- palantir/docs/foundry/preparation/overview.md · Documentation | Preparation [Planned Deprecation] > Overview · copied 2026-12-05 · 33 lines
  - 21 Terminology
- palantir/docs/foundry/preparation/preparation-tutorial.md · Documentation | Preparation [Planned Deprecation] > Create a simple preparation · copied 2026-12-05 · 103 lines
  - 27 1. Create a preparation · 41 2. Clean data · 45 › Trim whitespace · 67 › Transform `year` column to a date · 77 › Set geolocation values to `null` · 91 3. Save a cleaned version of a dataset
- palantir/docs/foundry/preparation/project-references.md · Documentation | Preparation [Planned Deprecation] > Project references · copied 2026-12-05 · 47 lines
  - 13 Project references · 25 Project-scoped preparations · 45 Enable Project scoping on your preparation
