Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/migrate-models

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/migrate-models/how-to.md · Documentation | Migrate from foundry_ml to palantir_models > Migration instructions: foundry_ml [planned deprecation] to palantir_models · copied 2026-12-05 · 264 lines
  - 13 Best practices · 17 › Migration methods · 31 › How to migrate a modeling repository in place · 45 Migration of a model built with `foundry_ml` in Code Repositories · 84 › Step 1: Open a new code repository with the model training template · 98 › Step 2: Author a model adapter · 142 › Step 3: Write the model training logic · 200 › Step 4: Write the model inference logic
  - 229 Migrating a model using MetricSets
- palantir/docs/foundry/migrate-models/migration-reference-faq.md · Documentation | Migrate from foundry_ml to palantir_models > Palantir models migration FAQ · copied 2026-12-05 · 79 lines
  - 11 Why might a dataset-backed model not appear on the campaign page? Which models are considered in use, and which are ignored? · 23 What happens after the deprecation date? · 31 Can a model be migrated without re-training? · 59 How are AIP-powered code suggestions generated? What is the resource usage of code suggestions? · 73 Why is AIP not able to provide suggestions?
- palantir/docs/foundry/migrate-models/overview.md · Documentation | Migrate from foundry_ml to palantir_models > Migrate to foundry_ml [planned deprecation] to palantir_models · copied 2026-12-05 · 48 lines
  - 17 Upgrade campaigns · 19 › Model migration campaign · 42 › Consuming resources migration campaign
