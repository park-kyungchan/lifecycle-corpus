Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/retention

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/retention/dataset-selectors.md · Documentation | Retention > Dataset selectors · copied 2026-12-05 · 121 lines
  - 17 In the following datasets · 25 › Example · 31 Datasets in the following folders · 37 › Example · 43 Is derived dataset · 54 › Example · 60 Is transforms dataset · 66 › Example · 72 Is in trash · 78 › Example · 84 Example of combined selectors · 88 › Apply a broad policy with exemptions in a specific folder · 98 › Select all datasets in a project except one
  - 107 Protecting datasets from retention · 113 Deprecated selectors · 115 › In compass name · 119 › In dataset paths
- palantir/docs/foundry/retention/manage-retention-policies.md · Documentation | Retention > Managing retention policies · copied 2026-12-05 · 74 lines
  - 23 Dataset selectors · 29 Transaction selectors · 37 Additional flags · 43 › Latest view transaction deletion · 51 Example policy · 63 Branch deletion
- palantir/docs/foundry/retention/navigation.md · Documentation | Retention > Navigation · copied 2026-12-05 · 61 lines
  - 11 Access Retention Policies application · 17 Home · 29 › Recommended policy view · 41 › Custom policy view · 53 › Legacy policy view
- palantir/docs/foundry/retention/overview.md · Documentation | Retention > Overview · copied 2026-12-05 · 29 lines
  - 23 Policy execution · 27 Manage retention policies
- palantir/docs/foundry/retention/policy-execution.md · Documentation | Retention > Policy execution · copied 2026-12-05 · 44 lines
  - 13 Transaction-level marking · 17 › Demonstration · 34 Mark and sweep
- palantir/docs/foundry/retention/transaction-selectors.md · Documentation | Retention > Transaction selectors · copied 2026-12-05 · 102 lines
  - 15 Only in branch · 27 Not in branch · 37 Transaction count · 58 View count · 72 Older than a certain duration · 78 Has been projected (advanced) · 82 No files in active view (advanced) · 86 › Ignore hidden files · 94 Only present in views older than (advanced) · 100 Is derived (advanced)
