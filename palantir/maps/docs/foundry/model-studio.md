Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/model-studio

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/model-studio/branching.md · Documentation | Model Studio > Branching · copied 2026-12-05 · 97 lines
  - 19 Create or select a branch · 34 Set up a training configuration · 44 Edit and test the configuration · 59 Review changes · 75 Rebase the configuration · 93 Merge changes into `main`
- palantir/docs/foundry/model-studio/configuration-compute-resources.md · Documentation | Configuration > Compute resources · copied 2026-12-05 · 31 lines
  - 19 Performance considerations · 21 › vCPUs · 25 › Memory · 29 › GPU
- palantir/docs/foundry/model-studio/configuration-inputs.md · Documentation | Configuration > Inputs · copied 2026-12-05 · 39 lines
  - 15 Dataset mapping · 23 › Preview · 29 › Filtering
- palantir/docs/foundry/model-studio/core-concepts.md · Documentation | Model Studio > Core concepts · copied 2026-12-05 · 41 lines
  - 13 Models · 17 › Experiments · 21 Trainers · 29 Training jobs · 37 Parameters
- palantir/docs/foundry/model-studio/faq.md · Documentation | Model Studio > FAQ · copied 2026-12-05 · 19 lines
  - 11 Can I use objects or media sets as inputs in Model Studio? · 15 Why are my modeling objective evaluation results showing my model as 100% accurate?
- palantir/docs/foundry/model-studio/navigation.md · Documentation | Model Studio > Navigation · copied 2026-12-05 · 81 lines
  - 13 Set up a model studio · 23 Home page · 37 › Training runs · 53 › Sidebar · 66 Configuration wizard
- palantir/docs/foundry/model-studio/overview.md · Documentation | Model Studio > Overview · copied 2026-12-05 · 36 lines
  - 15 Features · 23 Workflow
- palantir/docs/foundry/model-studio/trainers-classification.md · Documentation | Model trainers > Classification · copied 2026-12-05 · 83 lines
  - 17 Models trained · 33 Parameters · 48 › Advanced: Stacking configuration · 56 › Advanced: Hyperparameters · 81 Outputs
- palantir/docs/foundry/model-studio/trainers-regression.md · Documentation | Model trainers > Regression · copied 2026-12-05 · 84 lines
  - 17 Models trained · 35 Parameters · 49 › Advanced: Stacking configuration · 57 › Advanced: Hyperparameters · 82 Outputs
- palantir/docs/foundry/model-studio/trainers-timeseries-forecasting.md · Documentation | Model trainers > Time series forecasting · copied 2026-12-05 · 130 lines
  - 15 Models trained · 34 Datasets · 38 › Training dataset · 50 › Static dataset · 81 Parameters · 100 › Advanced: Hyperparameters · 126 Outputs
- palantir/docs/foundry/model-studio/troubleshooting.md · Documentation | Model Studio > Troubleshooting · copied 2026-12-05 · 23 lines
  - 13 No models trained · 17 Out of memory · 21 Frequency of train data is not provided and cannot be inferred
