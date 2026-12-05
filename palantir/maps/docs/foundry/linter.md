Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/linter

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/linter/impact-tracking.md · Documentation | Linter > Impact tracking · copied 2026-12-05 · 32 lines
  - 23 Disparities between impact metrics
- palantir/docs/foundry/linter/modes.md · Documentation | Linter > Modes · copied 2026-12-05 · 19 lines
  - 13 Resource Savings · 17 Pipeline Resilience
- palantir/docs/foundry/linter/overview.md · Documentation | Linter > Overview · copied 2026-12-05 · 43 lines
  - 23 Glossary
- palantir/docs/foundry/linter/recommendations.md · Documentation | Linter > Recommendations · copied 2026-12-05 · 55 lines
  - 17 Filter to recommendations · 23 Recommendation context · 27 Recommendation state · 35 › Snooze a recommendation · 45 › Assign a recommendation
- palantir/docs/foundry/linter/rules.md · Documentation | Linter > Rules · copied 2026-12-05 · 351 lines
  - 19 Code workbook pipeline crosses schedules · 29 Dataset build time exceeds threshold · 39 Dataset code out of date · 47 Dataset has a filtered projection · 55 Dataset should be view · 65 Dataset should use native acceleration · 71 Default branch unprotected · 79 Executor high memory ratio · 89 Incremental append dataset too many files · 99 Incremental over-provisioned cores
  - 109 Incremental replace dataset too many files · 113 Overlapping schedules · 121 Repository should only allow squash and merge · 127 Repository upgrade blocked · 135 Repository upgrades disabled · 143 Schedule always fails · 153 Schedule builds Code Workbook · 161 Schedule builds Contour analysis · 171 Schedule builds trashed dataset · 179 Schedule does not abort on failure
  - 187 Schedule exceeded duration mode disabled · 195 Schedule has no built datasets · 203 Schedule ignores irrelevant datasets · 209 Schedule inputs disconnected · 217 Schedule inputs unscheduled · 223 Schedule missing description · 229 Schedule missing name · 235 Schedule on branch · 245 Schedule outputs not targets · 251 Schedule potentially unused · 261 Schedule retries disabled
  - 269 Schedule scope invalid · 275 Schedule trigger is not input · 281 Schedule triggers itself · 287 Schedule triggers too often · 295 Schedule unnecessary force builds · 305 Snapshot dataset too many files · 309 Snapshot over-provisioned cores · 313 Spark plan potentially non-deterministic · 321 Transform should be lightweight · 327 Transform should build incrementally
  - 337 Transform should build locally · 347 User-scoped schedule
- palantir/docs/foundry/linter/sweep-schedules.md · Documentation | Linter > Sweep schedules · copied 2026-12-05 · 44 lines
  - 26 Edit a sweep schedule · 32 › Rule scopes · 42 › Resource scope
