Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/managing-entities

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/managing-entities/add-and-edit-entities.md · Documentation | Managing Entities > Adding and Managing Entities · copied 2026-12-05 · 76 lines
  - 11 Adding Entities · 23 Set Entity Configuration · 36 › Secrets · 44 › Advanced settings · 58 Entity installation requirements · 66 Entity upgrade requirements · 74 Editing existing Entities
- palantir/docs/apollo/managing-entities/overview.md · Documentation | Managing Entities > Overview · copied 2026-12-05 · 11 lines
- palantir/docs/apollo/managing-entities/prevent-product-release-upgrades-for-an-entity.md · Documentation | Managing Entities > Prevent Product Release upgrades for an Entity · copied 2026-12-05 · 52 lines
  - 26 Create a custom Release Channel · 32 Configure Entities to follow the new Release Channel
- palantir/docs/apollo/managing-entities/report-entities.md · Documentation | Managing Entities > Reporting Entities · copied 2026-12-05 · 15 lines
- palantir/docs/apollo/managing-entities/set-config-overrides.md · Documentation | Managing Entities > Setting config overrides · copied 2026-12-05 · 102 lines
  - 59 Config for Helm charts
- palantir/docs/apollo/managing-entities/stopping-and-starting-entities.md · Documentation | Managing Entities > Stopping and Starting Entities · copied 2026-12-05 · 24 lines
- palantir/docs/apollo/managing-entities/uninstalling-and-unmanaging-entities.md · Documentation | Managing Entities > Uninstalling and unmanaging Entities · copied 2026-12-05 · 67 lines
  - 17 Uninstalling an Entity · 59 Undo uninstallation
- palantir/docs/apollo/managing-entities/user-issued-commands.md · Documentation | Managing Entities > Issuing commands · copied 2026-12-05 · 106 lines
  - 17 Issue a command · 27 Command types · 29 › Install · 35 › Uninstall · 43 › Enforce config · 49 › Enforce config and version · 55 › Helm-Chart: Resource Restart · 69 Secrets · 73 Command execution · 79 › Command constraints and prioritization · 86 › Exploring issued and executed commands · 98 Canceling and aborting commands
