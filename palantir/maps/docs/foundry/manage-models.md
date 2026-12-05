Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/manage-models

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/manage-models/archive-model.md · Documentation | Modeling objective configuration > Archive models in an objective · copied 2026-12-05 · 32 lines
- palantir/docs/foundry/manage-models/branching-direct-model-deployments.md · Documentation | Manage a modeling project > Branching direct model deployments · copied 2026-12-05 · 76 lines
  - 15 Build and modify a deployment configuration · 30 Publish and use a model function on a branch · 38 Protect the deployment configuration · 42 Review and approve changes · 55 Rebase the deployment configuration · 72 Merge changes into the `main` branch
- palantir/docs/foundry/manage-models/compute-usage.md · Documentation | Modeling live deployment reference & FAQ > Live deployment compute usage · copied 2026-12-05 · 169 lines
  - 17 Measuring compute seconds · 68 Investigating Modeling Objective usage · 76 Drivers of increased or decreased usage · 85 Configuring usage · 91 Managing usage · 101 Usage calculation examples · 103 › Example 1: vCPU compute · 125 › Example 2: GPU compute · 142 › Example 3: Container-backed model compute
- palantir/docs/foundry/manage-models/configure-objective-metadata.md · Documentation | Modeling objective configuration > Configure objective metadata · copied 2026-12-05 · 33 lines
- palantir/docs/foundry/manage-models/create-a-model-deployment.md · Documentation | Manage a modeling project > Create a direct model deployment · copied 2026-12-05 · 150 lines
  - 17 1. Create a direct model deployment · 23 2. Configure a direct model deployment · 29 › Override adapter runtime configuration · 45 3. Publish a function for the deployment · 59 Automatic upgrades · 65 Automatic horizontal scaling · 69 Configure a schedule override · 87 Model API type safety · 97 Debug a direct model deployment · 101 › View logs and run history · 107 › View metrics
  - 113 › Debug a query · 121 Monitor a direct model deployment · 127 Explore model usage in Workflow Lineage · 131 Comparison: Direct model deployments vs Modeling Objective live deployments
- palantir/docs/foundry/manage-models/create-a-modeling-objective.md · Documentation | Manage a modeling project > Create a modeling objective · copied 2026-12-05 · 37 lines
  - 21 Configure modeling objective · 25 › Edit description · 31 › Edit objective metadata
- palantir/docs/foundry/manage-models/live-deployment-reference.md · Documentation | Manage a modeling project > API: Query a live deployment · copied 2026-12-05 · 270 lines
  - 22 Multi I/O endpoint · 36 › Examples: Query a live deployment with the multi I/O endpoint · 122 › Example: Multi I/O models · 146 Single I/O endpoint · 165 › Examples: Query a live deployment with the single I/O endpoint · 256 Environment URL · 260 Error handling
- palantir/docs/foundry/manage-models/live-faq.md · Documentation | Modeling live deployment reference & FAQ > Modeling Objective live deployment FAQ · copied 2026-12-05 · 63 lines
  - 13 What conda packages/environment will be included by default with my released Python model? · 17 What is the maximum amount of data that can be sent in a request to live? · 21 Can I create monitors for Modeling Objective live deployments? · 25 Can I include private libraries in addition to public libraries as part of my environment customization?
  - 33 Can I restrict who can create live deployments on my instance? · 37 Can I scale up my Python models? · 45 Can I run my Python models on GPU? · 49 Can I turn off my deployment to stop incurring cost? · 57 Can my Foundry ML Python models reach out to external APIs? · 61 Will a timeout occur during a live deployment request?
- palantir/docs/foundry/manage-models/model-inference-history.md · Documentation | Modeling objective configuration > Model inference history · copied 2026-12-05 · 79 lines
  - 18 Model inference history usage · 55 Frequently Asked Questions (FAQ) · 57 › What permissions are required to set up a model inference history on my live deployment? · 61 › Where can I save a model inference history dataset? · 65 › Can I write model inference history inputs and outputs to an existing dataset? · 69 › What happens if I remove my model inference history?
  - 73 › How do I temporarily enable/disable my model inference history? · 77 › Are there guarantees that all inference inputs will be logged to the model inference history?
- palantir/docs/foundry/manage-models/modeling-objective-settings.md · Documentation | Modeling objective configuration > Modeling objective settings · copied 2026-12-05 · 69 lines
  - 13 Checks · 17 Deployments · 23 Model metadata · 27 Appearance · 33 Advanced · 37 › Evaluation settings · 55 › Inference and metrics dataset naming
- palantir/docs/foundry/manage-models/models-in-the-ontology.md · Documentation | Modeling live deployment reference & FAQ > Models in the Ontology · copied 2026-12-05 · 11 lines
- palantir/docs/foundry/manage-models/release-model.md · Documentation | Modeling objective configuration > Release a model · copied 2026-12-05 · 41 lines
  - 19 Create a new staging release · 31 Create a new production release · 37 Release history
- palantir/docs/foundry/manage-models/review-model.md · Documentation | Modeling objective configuration > Review a model submission · copied 2026-12-05 · 15 lines
- palantir/docs/foundry/manage-models/set-up-batch.md · Documentation | Modeling objective configuration > Set up a batch deployment · copied 2026-12-05 · 57 lines
  - 13 Prerequisites · 21 Create deployment · 33 Resource configuration · 45 Automatically build deployment output
- palantir/docs/foundry/manage-models/set-up-checks.md · Documentation | Modeling objective configuration > Set up checks for all submissions · copied 2026-12-05 · 69 lines
  - 23 Configure objective checks · 33 Collaborate on model submission evaluation with checks · 43 Automatic evaluation-based checks · 57 Archive a check · 63 Filter models by check status
- palantir/docs/foundry/manage-models/set-up-live.md · Documentation | Modeling objective configuration > Set up and use a Modeling Objective live deployment · copied 2026-12-05 · 163 lines
  - 14 Requirements · 18 Create deployment · 30 Publish function · 40 › Status and health · 46 Test live deployment · 52 › Example command · 71 Deployment actions · 73 › Management actions · 86 › Resource configuration · 100 › View deployment service logs · 127 › View deployment metrics · 145 › Spark model support
- palantir/docs/foundry/manage-models/submit-model.md · Documentation | Modeling objective configuration > Submit a model to an objective · copied 2026-12-05 · 27 lines
  - 13 Submission via UI
