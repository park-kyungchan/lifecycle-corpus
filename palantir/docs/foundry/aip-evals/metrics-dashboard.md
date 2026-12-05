---
title: "Documentation | AIP Evals > View results in metrics dashboard"
source_url: "https://www.palantir.com/docs/foundry/aip-evals/metrics-dashboard/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Evaluations metrics dashboard

:::callout{theme="warning" title="Legacy"}
The evaluations metrics dashboard is in the [legacy](/docs/foundry/platform-overview/development-life-cycle/) phase of development, and no additional development is expected. We recommend using the **Results** tab in AIP Evals to view, compare, and debug evaluation suite run results. Learn more about [analyzing run results](/docs/foundry/aip-evals/analyze-run-results/).
:::

Metrics from evaluation suite runs are collected in reports that can be viewed in the AIP Evals metrics dashboard. Here, you can view charts and statistics or compare aggregate results from evaluation functions and/or results from individual test cases. Metric objectives are not supported in the dashboard view.

![The aggregate metrics view in the evaluations metrics dashboard](/docs/resources/foundry/aip-evals/evals-logic-metric-dashboard.png)

To access the dashboard from the AIP Logic sidebar, select the **View metrics dashboard** icon in the run results dialog. Alternatively, select the **Open metrics dashboard** icon in the header of the evaluation suite page.

![Access the metrics dashboard from the run results dialog in AIP Logic or from the evaluation suite header.](/docs/resources/foundry/aip-evals/aip-evals-metrics-dashboard-access.png)

For deeper analysis and debugging, you can access the LLM trace viewer. Navigate to the **View tests** tab and double click into a test case to open the trace viewer. Here, you will be able to view execution information outlining how the function result was computed. If you are using a custom LLM as a judge evaluator, the LLM trace viewer will also include information about the decision-making process of the LLM judge.

![Navigate from the metrics dashboard to the LLM trace viewer.](/docs/resources/foundry/aip-evals/aip-evals-metric-dashboard-debug-trace.gif)
