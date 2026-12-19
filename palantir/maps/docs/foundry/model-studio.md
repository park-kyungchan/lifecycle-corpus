Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/model-studio

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/model-studio/branching.md · Documentation | Model Studio > Branching · copied 2026-12-05 · 97 lines
  - 19 Create or select a branch · 34 Set up a training configuration · 44 Edit and test the configuration · 59 Review changes · 75 Rebase the configuration · 93 Merge changes into `main`
- palantir/docs/foundry/model-studio/chain-training-runs.md · Documentation | Model Studio > Chain training runs · copied 2026-12-19 · 60 lines
  - 20 How chaining works · 30 Choose a starting model · 43 Starting model versions · 53 Run a chained training run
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
- palantir/docs/foundry/model-studio/resume-training.md · Documentation | Model Studio > Resume training · copied 2026-12-19 · 31 lines
- palantir/docs/foundry/model-studio/trainers-classification.md · Documentation | Model trainers > Classification · copied 2026-12-05 · 83 lines
  - 17 Models trained · 33 Parameters · 48 › Advanced: Stacking configuration · 56 › Advanced: Hyperparameters · 81 Outputs
- palantir/docs/foundry/model-studio/trainers-dpo.md · Documentation | Model trainers > Direct preference optimization · copied 2026-12-19 · 237 lines
  - 13 Prerequisites · 21 Prepare training data · 34 › Create a preference dataset with Python · 67 › Create tool-call preferences with Python · 126 › Create image preference pairs with Python · 167 Run training · 176 Resume an interrupted training run · 180 Parameters · 198 › Low-rank adaptation · 208 Validation · 225 Evaluate and register the model · 234 Related trainers
- palantir/docs/foundry/model-studio/trainers-grpo.md · Documentation | Model trainers > Group relative policy optimization · copied 2026-12-19 · 431 lines
  - 15 Prerequisites · 23 Prepare your agent · 31 Create the agent input dataset · 72 › Choose a starting condition · 82 Reset Ontology state between attempts · 88 › Add a startup reset to the agent · 186 › Pass the reset flag from your dataset · 232 Define a reward function · 265 › Inspect the right evidence · 269 › Score Ontology edits in the rollout's scenario · 297 › Score a group together
  - 333 Run training · 350 Resume an interrupted training run · 354 Parameters · 371 › Low-rank adaptation · 381 › Rollout and token limits · 398 › Resource sizing · 411 Validation · 428 Related trainers
- palantir/docs/foundry/model-studio/trainers-regression.md · Documentation | Model trainers > Regression · copied 2026-12-05 · 84 lines
  - 17 Models trained · 35 Parameters · 49 › Advanced: Stacking configuration · 57 › Advanced: Hyperparameters · 82 Outputs
- palantir/docs/foundry/model-studio/trainers-sft.md · Documentation | Model trainers > Supervised fine-tuning · copied 2026-12-19 · 239 lines
  - 13 Prerequisites · 21 Prepare training data · 28 › Create a dataset with Python · 66 › Messages column · 99 › Tool definitions column · 120 › Create tool-calling conversations with Python · 181 Run training · 193 Resume an interrupted training run · 197 Parameters · 209 › Low-rank adaptation · 219 Validation · 236 Related trainers
- palantir/docs/foundry/model-studio/trainers-timeseries-forecasting.md · Documentation | Model trainers > Time series forecasting · copied 2026-12-05 · 130 lines
  - 15 Models trained · 34 Datasets · 38 › Training dataset · 50 › Static dataset · 81 Parameters · 100 › Advanced: Hyperparameters · 126 Outputs
- palantir/docs/foundry/model-studio/troubleshooting.md · Documentation | Model Studio > Troubleshooting · copied 2026-12-05 · 23 lines
  - 13 No models trained · 17 Out of memory · 21 Frequency of train data is not provided and cannot be inferred
- palantir/docs/foundry/model-studio/tutorial-fine-tune-a-language-model.md · Documentation | Model Studio > Fine-tune a language model in Model Studio · copied 2026-12-19 · 194 lines
  - 13 Prerequisites · 17 Tutorial scenario · 21 Prepare the conversations · 76 Configure and train the model · 100 Evaluate the model in a workflow · 182 Compare your results
