Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/managing-modules

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/managing-modules/composite-modules.md · Documentation | Managing Modules > Composite Modules · copied 2026-12-05 · 364 lines
  - 13 Define submodules in a Module YAML file · 60 Submodule definition · 72 › `name` · 76 › `version` · 80 › `key` (optional) · 103 › `variableOverrides` (optional) · 204 › `entityOverrides` (optional)
- palantir/docs/apollo/managing-modules/create-module-ui.md · Documentation | Managing Modules > Create, edit, and delete a Module · copied 2026-12-19 · 459 lines
  - 17 Create a Module · 19 › Prerequisites · 25 › Configure the Module · 43 › Entities · 165 › Variables · 238 › Publish the Module to Apollo · 248 View your Module · 254 Example: Control Plane Module · 279 Edit a Module · 299 › Evolving a Module: Adding a new variable · 307 › Evolving a Module: Deleting a variable · 319 › Evolving a Module: Renaming a variable
  - 323 › Evolving a Module: Uninstalling an Entity · 335 › Evolving a Module: Moving an Entity from one Module to another Module · 348 › Evolving a Module: Managing config overrides with Modules · 433 › Pausing Module updates · 449 Delete a Module
- palantir/docs/apollo/managing-modules/git-module.md · Documentation | Managing Modules > Store Module definitions in Git repositories · copied 2026-12-05 · 120 lines
  - 25 › `apollo-cli module create` · 53 › `apollo-cli module lock` · 81 › `apollo-cli module update` · 106 › `version: local`
- palantir/docs/apollo/managing-modules/install-module.md · Documentation | Managing Modules > Install a Module · copied 2026-12-05 · 70 lines
  - 37 Fulfilling secret requirements during Module installation · 43 Managing existing Entities using a Module · 53 Uninstalling a Module
- palantir/docs/apollo/managing-modules/overview.md · Documentation | Managing Modules > Overview · copied 2026-12-05 · 31 lines
- palantir/docs/apollo/managing-modules/update-module-installation.md · Documentation | Managing Modules > Update a Module installation · copied 2026-12-05 · 58 lines
  - 33 Configure the Module update approval mode · 54 Manual updates
