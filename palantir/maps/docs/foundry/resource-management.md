Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/resource-management

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/resource-management/analysis.md · Documentation | Resource Management > Analysis · copied 2026-12-05 · 25 lines
- palantir/docs/foundry/resource-management/anomaly-detection.md · Documentation | Resource Management > Anomaly detection · copied 2026-12-05 · 67 lines
  - 28 Scopes · 32 Strategies · 39 Permissions · 49 View all anomaly detectors · 55 Create an anomaly detector · 61 Delete an anomaly detector
- palantir/docs/foundry/resource-management/budgets.md · Documentation | Resource Management > Budgets · copied 2026-12-05 · 68 lines
  - 17 Budget properties · 30 Budget scope · 37 Budget permissions · 46 View all budgets · 52 Create a budget · 62 Delete a budget
- palantir/docs/foundry/resource-management/configure-access.md · Documentation | Resource Management > Configure access · copied 2026-12-05 · 33 lines
  - 29 Project usage
- palantir/docs/foundry/resource-management/ecosystem.md · Documentation | Resource Management > Ecosystem · copied 2026-12-05 · 28 lines
- palantir/docs/foundry/resource-management/foundry-usage-and-limits.md · Documentation | Resource Management > Foundry usage and limits · copied 2026-12-05 · 64 lines
  - 17 Before you begin · 29 View enrollment utilization · 40 Compare usage by organization · 48 View usage by user · 54 Request a limit increase · 58 Interpret the data
- palantir/docs/foundry/resource-management/monitors.md · Documentation | Resource Management > Monitors · copied 2026-12-05 · 76 lines
  - 30 Monitor scopes · 36 Permissions · 46 View all monitors · 52 Create a monitor · 70 Delete a monitor
- palantir/docs/foundry/resource-management/overview-tab.md · Documentation | Resource Management > Overview tab · copied 2026-12-05 · 20 lines
- palantir/docs/foundry/resource-management/overview.md · Documentation | Resource Management > Overview · copied 2026-12-05 · 42 lines
  - 25 Usage visibility · 40 › Conceptual hierarchy
- palantir/docs/foundry/resource-management/project-usage.md · Documentation | Resource Management > Project usage · copied 2026-12-05 · 23 lines
- palantir/docs/foundry/resource-management/resource-queues.md · Documentation | Resource Management > Resource Queues · copied 2026-12-05 · 121 lines
  - 25 Enrollment details · 33 › Set enrollment limits · 37 Resource queue details · 47 › Create resource queues · 53 › Resource queue types · 69 › Assign projects to resource queues · 93 Compute group details · 97 Compute types · 113 Utilization history · 119 › Set up utilization monitors
- palantir/docs/foundry/resource-management/usage-types.md · Documentation | Resource Management > Usage types · copied 2026-12-05 · 288 lines
  - 13 Foundry compute · 19 › Wall-clock time · 25 › Parallelized batch compute · 41 › Parallelized interactive compute · 54 › Parallelized continuous compute · 69 › Units of measurement in parallelized compute · 140 Query compute-seconds · 147 Ontology volume · 159 Foundry storage · 170 Ontology volume usage attribution · 188 Job attribution · 194 Usage units · 196 › Compute-second
  - 200 › Gigabyte-month · 232 List of Foundry applications and associated usage · 234 › Data transformation · 250 › Analytics · 263 › Model and AI integration · 270 › Ontology and application building
