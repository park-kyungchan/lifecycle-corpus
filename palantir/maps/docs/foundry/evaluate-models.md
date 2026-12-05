Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/evaluate-models

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/evaluate-models/customize-metric-views.md · Documentation | Evaluate models > Customize modeling objective metric views · copied 2026-12-05 · 55 lines
  - 17 Getting started · 31 Creating tabs and pinning metrics
- palantir/docs/foundry/evaluate-models/evaluator-binary-classification.md · Documentation | Model evaluators > Binary classification · copied 2026-12-05 · 64 lines
  - 15 Included metrics · 42 Configuration · 46 › Required fields · 53 › Optional fields
- palantir/docs/foundry/evaluate-models/evaluator-custom.md · Documentation | Model evaluators > Custom model evaluator · copied 2026-12-05 · 264 lines
  - 15 Custom evaluator inside a modeling objective · 27 Create a custom evaluator · 36 › Create a code repository · 50 Implement a custom evaluator · 56 › Evaluator interface · 74 › Evaluator documentation · 88 › Example evaluator implementation · 123 › Parameterize an evaluator · 146 › Example evaluator with configuration fields · 208 Reference classes · 212 › Field · 222 › ComputedMetricValue
  - 239 › MetricValue
- palantir/docs/foundry/evaluate-models/evaluator-regression.md · Documentation | Model evaluators > Regression · copied 2026-12-05 · 47 lines
  - 15 Included metrics · 32 Configuration · 36 › Required fields · 43 › Optional fields
- palantir/docs/foundry/evaluate-models/metric-sets-reference.md · Documentation | Evaluate models > MetricSet reference · copied 2026-12-05 · 195 lines
  - 61 MetricSets in Code Repositories · 100 Input dataset · 110 Metric Types · 112 › Numerical metrics · 121 › Chart metrics · 142 › Image metrics · 154 Validation data subsets · 191 Updating metrics
- palantir/docs/foundry/evaluate-models/model-evaluation-automatic.md · Documentation | Evaluate models > Automatically evaluate model performance · copied 2026-12-05 · 129 lines
  - 17 Configure model evaluation · 21 › Enable pipeline management · 29 › Configure automatic model inference or evaluation · 39 Add evaluation datasets · 64 Configure evaluation libraries · 80 Configure evaluation subsets · 94 › Classification buckets · 98 › Quantitative buckets · 113 › Multi-field subsets · 121 › Review evaluation subset preview · 127 Save evaluation configuration
- palantir/docs/foundry/evaluate-models/model-evaluation-code.md · Documentation | Evaluate models > Evaluate model performance in code · copied 2026-12-05 · 223 lines
  - 21 Evaluate a model in Code Workbook · 116 Evaluate a model in Code Repositories · 221 Updating metrics
- palantir/docs/foundry/evaluate-models/review-model-metrics.md · Documentation | Evaluate models > Review model metrics in the evaluation dashboard · copied 2026-12-05 · 60 lines
  - 15 Evaluation dashboard · 25 › Select an input dataset · 35 Select models for evaluation · 41 › Select models · 45 › Search for models · 56 Evaluation dashboard layout
