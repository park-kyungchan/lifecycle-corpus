Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/foundry-rules

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/foundry-rules/add-a-custom-property.md · Documentation | Settings & customization > Add a custom property · copied 2026-12-05 · 43 lines
- palantir/docs/foundry/foundry-rules/author-and-run-a-rule.md · Documentation | Deploy > Author and run a rule · copied 2026-12-05 · 36 lines
- palantir/docs/foundry/foundry-rules/common-issues.md · Documentation | Foundry Rules > Troubleshooting reference (formerly Taurus) · copied 2026-12-05 · 91 lines
  - 13 Error messages · 15 › `ReadonlyObjectError` · 19 › 400: `Actions:InvalidParametersForApply` · 23 Proposal diff not displayed correctly for custom property · 37 Older errors · 41 › `Taurus:MissingOntologyInformation` · 50 › `TransformsGradlePlugin:StaticTaurusDependencyDisallowed` · 62 › The Rule Editor preview does not match the output from the Foundry Rules transform
  - 82 › `Taurus:UnknownMeasureName`
- palantir/docs/foundry/foundry-rules/configure-rule-actions.md · Documentation | Legacy Foundry Rules setup (Taurus) > Configure rule Actions · copied 2026-12-05 · 28 lines
- palantir/docs/foundry/foundry-rules/configure-timeseries-foundry-rules.md · Documentation | Legacy Foundry Rules setup (Taurus) > Configure time series for Foundry Rules · copied 2026-12-05 · 69 lines
  - 17 Workshop application · 27 Transforms pipeline · 31 Additional inputs · 40 › Example · 59 › Project references
- palantir/docs/foundry/foundry-rules/configure-transforms-pipeline.md · Documentation | Legacy Foundry Rules setup (Taurus) > Configure transforms pipeline · copied 2026-12-05 · 164 lines
  - 17 Example transform · 78 Using `@AdditionalInputs` to add Ontology inputs · 99 Input and output datasets · 116 Foundry Rules rule runner · 140 Rule Action datasets · 160 › Reference implementation
- palantir/docs/foundry/foundry-rules/configure-workflow.md · Documentation | Deploy > Configure workflow · copied 2026-12-05 · 51 lines
  - 39 Advanced configurations · 41 › Alternate backing datasets
- palantir/docs/foundry/foundry-rules/configure-workshop-app.md · Documentation | Legacy Foundry Rules setup (Taurus) > Configure Workshop application · copied 2026-12-05 · 42 lines
- palantir/docs/foundry/foundry-rules/core-concepts.md · Documentation | Core concepts > Overview · copied 2026-12-05 · 22 lines
- palantir/docs/foundry/foundry-rules/customization.md · Documentation | Settings & customization > Overview · copied 2026-12-05 · 19 lines
- palantir/docs/foundry/foundry-rules/customize-foundry-rules-pipeline.md · Documentation | Settings & customization > Customize Foundry Rules pipeline (formerly Taurus) · copied 2026-12-05 · 53 lines
  - 17 Use cases · 27 Instructions
- palantir/docs/foundry/foundry-rules/deploy-foundry-rules.md · Documentation | Deploy > Overview · copied 2026-12-05 · 21 lines
- palantir/docs/foundry/foundry-rules/deploy-timeseries-foundry-rules.md · Documentation | Time series > Deploy time series Foundry Rules (formerly Taurus) · copied 2026-12-05 · 22 lines
- palantir/docs/foundry/foundry-rules/deploy-workflow.md · Documentation | Deploy > Deploy workflow · copied 2026-12-05 · 42 lines
  - 28 FAQ · 30 › How do I change the submission criteria on the action types?
- palantir/docs/foundry/foundry-rules/enable-optional-features.md · Documentation | Settings & customization > Enable optional features · copied 2026-12-05 · 30 lines
- palantir/docs/foundry/foundry-rules/foundry-rules-workflow-configuration.md · Documentation | Core concepts > Foundry Rules workflow configuration (formerly Taurus) · copied 2026-12-05 · 37 lines
  - 13 Workflow inputs · 19 Workflow outputs · 25 Transform configuration · 31 Rule execution
- palantir/docs/foundry/foundry-rules/legacy-foundry-rules-setup-taurus.md · Documentation | Legacy Foundry Rules setup (Taurus) > Overview · copied 2026-12-05 · 35 lines
  - 15 Transforms pipeline · 21 Workshop application · 29 Rule Actions
- palantir/docs/foundry/foundry-rules/marketplace.md · Documentation | Foundry Rules > Add Foundry Rules to a Marketplace product (formerly Taurus) · copied 2026-12-05 · 34 lines
  - 13 Supported features · 17 Add Foundry Rules workflows to products
- palantir/docs/foundry/foundry-rules/migrate-to-foundry-rules.md · Documentation | Legacy Foundry Rules setup (Taurus) > Migrate to Foundry Rules · copied 2026-12-05 · 136 lines
  - 22 Migration considerations · 35 › Migrate Taurus workflow to Foundry Rules workflow · 94 Verify migration · 104 FAQs
- palantir/docs/foundry/foundry-rules/object-model.md · Documentation | Core concepts > Object model · copied 2026-12-05 · 43 lines
  - 16 › Rules · 31 › Proposals
- palantir/docs/foundry/foundry-rules/overview.md · Documentation | Foundry Rules > Overview (formerly Taurus) · copied 2026-12-05 · 28 lines
  - 22 Example use cases
- palantir/docs/foundry/foundry-rules/permitted-and-default-output-values.md · Documentation | Settings & customization > Permitted and default output values · copied 2026-12-05 · 54 lines
  - 19 Behavior and example use case · 29 Configuration options · 36 › Column values · 44 › Static values
- palantir/docs/foundry/foundry-rules/rule-logic.md · Documentation | Core concepts > Rule logic · copied 2026-12-05 · 47 lines
  - 21 Inputs · 31 Logic blocks · 37 Rule output
- palantir/docs/foundry/foundry-rules/rule-permissions.md · Documentation | Settings & customization > Permissions for editing rules · copied 2026-12-05 · 32 lines
- palantir/docs/foundry/foundry-rules/timeseries-concepts.md · Documentation | Time series > Time series rules [Sunset] · copied 2026-12-05 · 37 lines
  - 21 Time series boards · 25 › Add Timeseries board · 31 › Timeseries Search board
- palantir/docs/foundry/foundry-rules/upgrade-to-use-rule-actions.md · Documentation | Legacy Foundry Rules setup (Taurus) > Upgrade to use rule Actions · copied 2026-12-05 · 49 lines
- palantir/docs/foundry/foundry-rules/workshop-application.md · Documentation | Core concepts > Workshop application · copied 2026-12-05 · 36 lines
  - 18 Rule Editor · 29 Proposal Reviewer
