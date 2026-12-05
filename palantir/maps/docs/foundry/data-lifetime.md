Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/data-lifetime

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/data-lifetime/FAQ.md · Documentation | Workflows > FAQ · copied 2026-12-05 · 29 lines
  - 11 › How do I find the transaction ID of a dataset to use the transaction filter in the Data Lifetime application? · 15 › Does the **History** tab within a policy allow me to view when a dataset was deleted? · 19 › Can deletion policies be applied to media sets or model assets?
  - 23 › I have concerns regarding compute costs after initiating a sizable deletion request. Could you provide more information about the potential implications? · 27 › How long does it take to delete previous transactions after a new SNAPSHOT is built, specifically if I have a "latest view only" policy?
- palantir/docs/foundry/data-lifetime/core-concepts-data-lifetime.md · Documentation | Data Lifetime > Core concepts · copied 2026-12-05 · 68 lines
  - 13 Data Lifetime policies · 22 › Retention policies vs. lineage-aware retention policies · 34 › Permissions and roles
- palantir/docs/foundry/data-lifetime/creating-a-deletion-policy.md · Documentation | Workflows > Create a deletion policy · copied 2026-12-05 · 33 lines
- palantir/docs/foundry/data-lifetime/deletion-policies-implications.md · Documentation | Workflows > Implications of deletion policies · copied 2026-12-05 · 32 lines
  - 15 Fixed deletion date policy · 19 Keep latest view only policy
- palantir/docs/foundry/data-lifetime/getting-started.md · Documentation | Data Lifetime > Getting started · copied 2026-12-05 · 34 lines
  - 13 Access the Data Lifetime application · 28 Safeguard policy use
- palantir/docs/foundry/data-lifetime/overview.md · Documentation | Data Lifetime > Overview · copied 2026-12-05 · 21 lines
- palantir/docs/foundry/data-lifetime/policy-overrides.md · Documentation | Workflows > Create a policy override · copied 2026-12-05 · 31 lines
  - 13 Configure policy overrides · 19 › Override inherited policies · 25 › Override without superseding policy
- palantir/docs/foundry/data-lifetime/removing-a-policy.md · Documentation | Workflows > Remove a deletion policy · copied 2026-12-05 · 21 lines
- palantir/docs/foundry/data-lifetime/view-changes-applied-policy.md · Documentation | Workflows > View policy activity history · copied 2026-12-05 · 19 lines
