Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/model-integration

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/model-integration/evaluations.md · Documentation | Core concepts > Evaluations · copied 2026-12-05 · 45 lines
  - 15 Integrate evaluations into model training code
- palantir/docs/foundry/model-integration/experiments.md · Documentation | Core concepts > Experiments · copied 2026-12-05 · 97 lines
  - 15 Integrate experiments into model training code · 48 › Code Workspaces · 70 › Code Repositories
- palantir/docs/foundry/model-integration/functions-on-models.md · Documentation | Core concepts > Functions on models · copied 2026-12-05 · 66 lines
  - 13 Publish a function for your model · 19 Call a model function in code
- palantir/docs/foundry/model-integration/getting-started.md · Documentation | Model connectivity & development > Getting started · copied 2026-12-05 · 34 lines
  - 17 Common model creation workflows · 24 Deploying a model for inference and consumption · 31 Registering a model for use in the Ontology
- palantir/docs/foundry/model-integration/gpu-training.md · Documentation | Developer guides > Train models with GPUs · copied 2026-12-05 · 243 lines
  - 13 Prerequisites · 23 Use a GPU in Jupyter® and VS Code Workspaces · 38 › Troubleshooting · 90 Use a GPU in Code Repositories · 113 › Install GPU-enabled packages in Code Repositories · 153 Python library considerations · 157 › GPU-enabled packages in conda · 163 › Pip · 167 Verify GPU usage · 169 › GPU usage in PyTorch · 205 › Inspect GPU usage · 214 Run inference with sidecar when using GPUs
- palantir/docs/foundry/model-integration/marketplace-models.md · Documentation | Developer guides > Deploy models with DevOps and Marketplace · copied 2026-12-05 · 120 lines
  - 13 Supported features · 17 › Package a model · 45 › Use a model as a product input · 51 › Live deployments · 85 › Model functions · 115 Unsupported modeling features and limitations
- palantir/docs/foundry/model-integration/model-functions-guide.md · Documentation | Developer guides > Model functions · copied 2026-12-05 · 142 lines
  - 17 Publish a model function · 37 Function version upgrades · 41 › Direct model deployments: Automatic function version publication for each version · 49 › Modeling Objectives: Create new version after releasing if the API changed · 61 › Model API change · 71 › Upgrading a model function dependency in Code Repositories · 81 Row-wise publishing
- palantir/docs/foundry/model-integration/model-studio.md · Documentation | Core concepts > Model Studio · copied 2026-12-05 · 15 lines
- palantir/docs/foundry/model-integration/models.md · Documentation | Core concepts > Models · copied 2026-12-05 · 35 lines
  - 22 › Architecture
- palantir/docs/foundry/model-integration/objectives.md · Documentation | Core concepts > Modeling Objectives · copied 2026-12-05 · 69 lines
  - 19 Submissions · 23 Releases · 33 Deployments · 41 › Types of Deployments · 57 Metrics · 67 Metadata
- palantir/docs/foundry/model-integration/overview.md · Documentation | Model connectivity & development > Overview · copied 2026-12-05 · 41 lines
  - 19 Sources · 25 Modeling Objectives · 35 Models in the Ontology
- palantir/docs/foundry/model-integration/tutorial-conclusion.md · Documentation | Tutorial: Supervised machine learning > Conclusion and next steps · copied 2026-12-05 · 37 lines
  - 26 Next steps
- palantir/docs/foundry/model-integration/tutorial-evaluate-manage-models.md · Documentation | Tutorial: Supervised machine learning > Evaluate a model in the Modeling Objectives application · copied 2026-12-05 · 131 lines
  - 20 3.1 What is a modeling objective? · 28 3.2 How to configure automatic model evaluation · 40 › Configure model evaluation · 54 › Configure evaluation library · 64 › Configure evaluation subsets · 95 3.3 How to build metrics pipelines · 111 3.4 How to evaluate models in the evaluation dashboard · 129 Next step
- palantir/docs/foundry/model-integration/tutorial-intro.md · Documentation | Tutorial: Supervised machine learning > Overview · copied 2026-12-05 · 32 lines
- palantir/docs/foundry/model-integration/tutorial-productionize.md · Documentation | Tutorial: Supervised machine learning > Productionize a model · copied 2026-12-05 · 191 lines
  - 19 4.1 Release a model in modeling objective · 33 › What is a release in a modeling objective? · 39 › Release management · 49 4.2 How to create a batch deployment for batch processing · 79 4.3 How to create an interactive live endpoint for your model · 131 Next step
- palantir/docs/foundry/model-integration/tutorial-set-up-project.md · Documentation | Tutorial: Supervised machine learning > Set up a machine learning project in Foundry · copied 2026-12-05 · 116 lines
  - 18 1.1 How to structure a Foundry project for machine learning · 35 › Completed project structure · 39 1.2 How to manage data for machine learning · 54 › Completed data folder · 58 1.3 How to manage machine learning models · 64 › Code Repositories · 70 › Integrate an existing model · 81 1.4 How to manage machine learning projects · 114 Next step
- palantir/docs/foundry/model-integration/tutorial-train-code-repositories.md · Documentation | Tutorial: Supervised machine learning > Train a model in Code Repositories · copied 2026-12-05 · 265 lines
  - 21 2c.1 How to create a code repository for model training · 33 2c.2 How to split feature data for testing and training · 68 2c.3 How to author model training logic in Code Repositories · 74 › Model dependencies · 84 › Model adapter logic · 128 › Model training Logic · 189 › (Optional) Log metrics and hyperparameters to a model experiment · 195 2c.4 How to run batch inference
  - 197 › In Code Repositories · 230 › In Pipeline Builder · 234 2c.5 Optional: Configure live inference · 238 2c.6 How to view a model and submit it to a modeling objective · 256 Next step
- palantir/docs/foundry/model-integration/tutorial-train-jupyter-notebook.md · Documentation | Tutorial: Supervised machine learning > Train a model in Jupyter® notebooks · copied 2026-12-05 · 278 lines
  - 21 2b.1 How to create a notebook for model training · 37 2b.2 How to split feature data for testing and training · 41 › Import a dataset into a Code Workspace · 55 › Split data into testing and training · 69 › Save test dataset to Foundry · 85 2b.3 How to train a model in Code Workspaces · 92 › Model dependencies · 108 › Model training
  - 140 › (Optional) Log metrics and hyperparameters to a model experiment · 146 2b.4 How to publish a model from Code Workspaces · 224 2b.5 Optional: Configure inference or retraining jobs · 230 2b.6 How to view a model and submit it to a modeling objective · 238 Troubleshooting · 242 › NotImplementedError: Model adapter `api` not defined
  - 255 › NotImplementedError: Model adapter predict method not defined · 259 › ModuleNotFoundError or ImportError when importing the adapter · 263 Next steps
- palantir/docs/foundry/model-integration/tutorial-train-model-studio.md · Documentation | Tutorial: Supervised machine learning > Train a model in Model Studio · copied 2026-12-05 · 105 lines
  - 20 2a.1 Create a model studio · 28 2a.2 Configure a Model Studio training job · 36 › Dataset mapping · 52 › Parameter configuration · 69 › Resource configuration · 79 2a.3 Monitor a training job · 87 2a.4 View the model and submit it to a modeling objective · 95 Next steps
- palantir/docs/foundry/model-integration/what-to-use.md · Documentation | Core concepts > Selecting the right modeling tool · copied 2026-12-05 · 87 lines
  - 15 Feature engineering · 23 No-code model training · 27 Pro-code model training · 29 › Available libraries · 33 › Code authoring environments · 40 › Training metrics tracking · 46 › Post-training evaluation · 52 Batch inference · 63 Streaming inference · 69 Model deployment · 80 Functions integration
