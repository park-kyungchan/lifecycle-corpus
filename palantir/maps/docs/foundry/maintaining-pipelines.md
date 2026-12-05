Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/maintaining-pipelines

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/maintaining-pipelines/define-data-expectations.md · Documentation | Maintaining pipelines > Define data expectations · copied 2026-12-05 · 63 lines
  - 15 Benefits of using Data Expectations · 21 Terminology · 29 How does it work? · 31 › Define · 43 › Run · 51 › Monitor · 59 › Incremental
- palantir/docs/foundry/maintaining-pipelines/overview.md · Documentation | Maintaining pipelines > Overview · copied 2026-12-05 · 52 lines
  - 25 Prerequisites and expectations · 39 Pipeline maintenance responsibilities
- palantir/docs/foundry/maintaining-pipelines/recommended-health-checks.md · Documentation | Maintaining pipelines > Recommended health checks · copied 2026-12-05 · 186 lines
  - 21 Prerequisite knowledge · 30 Important monitoring concepts · 32 › Unit of monitoring: Resolved schedules · 52 › Understand what is built in practice · 62 › Target vs. output · 84 Where should health checks be installed on a schedule? · 92 › Checks on schedules · 99 › Checks on inputs · 109 › Checks on outputs · 120 › Optional checks · 131 › Summary Table
- palantir/docs/foundry/maintaining-pipelines/stability-recommendations.md · Documentation | Maintaining pipelines > Stability recommendations · copied 2026-12-05 · 75 lines
  - 13 Version all changes · 21 Isolate common data quality errors · 63 Handling shared resources · 71 Avoid partial runs
- palantir/docs/foundry/maintaining-pipelines/support-processes.md · Documentation | Maintaining pipelines > Recommended support processes · copied 2026-12-05 · 49 lines
  - 35 Alerting Mechanisms
