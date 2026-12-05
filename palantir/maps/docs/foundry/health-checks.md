Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/health-checks

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/health-checks/builds-checks-faq.md · Documentation | Health checks > Builds and checks FAQ · copied 2026-12-05 · 231 lines
  - 28 How do I resolve general errors? · 43 How do I understand a long or confusing error message? · 64 Why are my builds "waiting for resources"? · 78 Why are my builds taking longer to run? · 91 How do I resolve imbalanced (skewed) joins? · 157 What does “shrinkwrap” mean when referenced in an error message? · 182 Seeing “PERMISSION\_DENIED” in error message
  - 192 How do I resolve the “Waiting for input dependencies to be computed” error message? · 206 My CI job fails because repository does not own dataset · 223 Why are my checks failing on timeout?
- palantir/docs/foundry/health-checks/check-evaluation.md · Documentation | Health checks > Check evaluation · copied 2026-12-05 · 40 lines
  - 13 Automatically · 26 › Check Passes · 32 › Check Fails · 36 Manual Schedules
- palantir/docs/foundry/health-checks/check-types.md · Documentation | Health checks > Types of checks · copied 2026-12-05 · 50 lines
  - 13 › Job-level checks vs. schedule-level checks · 32 › Freshness checks · 48 › Can I abort builds when health checks fail?
- palantir/docs/foundry/health-checks/checks-reference.md · Documentation | Health checks > Checks reference · copied 2026-12-05 · 422 lines
  - 44 Status checks · 46 › Schedule status · 59 › Build status · 72 › Job status · 93 › Sync status · 105 Time checks · 107 › Build duration · 121 › Data freshness · 133 › Sync duration · 146 › Sync freshness · 158 › Time since last updated · 172 › Time since sync last updated · 184 Size checks · 186 › Dataset file count · 198 › Dataset partition · 207 › Row count · 221 › Transaction file count
  - 233 › Transaction file size · 245 Content checks · 247 › Allowed column values · 259 › Approximate unique percentage · 271 › Column regex · 283 › Approximate column relation · 296 › Date range · 307 › Null percentage · 320 › Numeric mean · 333 › Numeric median · 346 › Numeric range · 358 › Primary key · 368 Schema checks · 370 › Column · 382 › Column count · 392 › Schema
  - 412 Approximate standard deviation
- palantir/docs/foundry/health-checks/marketplace-data-health.md · Documentation | Health checks > Add health checks to a Marketplace product · copied 2026-12-05 · 27 lines
  - 13 Supported features · 25 Adding Data Health checks to products
- palantir/docs/foundry/health-checks/notifications.md · Documentation | Health checks > Notifications and issues · copied 2026-12-05 · 39 lines
  - 13 Foundry Notifications · 19 Email Notifications · 27 Integrating with Issues
- palantir/docs/foundry/health-checks/overview.md · Documentation | Health checks > Overview · copied 2026-12-05 · 60 lines
  - 19 Create and configure health checks · 30 › Health tab · 40 › Add new health checks to multiple datasets · 50 Viewing health · 54 › Pipeline health · 58 › Platform-wide health
- palantir/docs/foundry/health-checks/watching-checks.md · Documentation | Health checks > Watching checks · copied 2026-12-05 · 42 lines
  - 31 Watching all checks on a dataset · 37 Pausing and removing checks
