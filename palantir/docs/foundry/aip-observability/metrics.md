---
title: "Documentation | Ontology and AIP observability > Metrics"
source_url: "https://www.palantir.com/docs/foundry/aip-observability/metrics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Metrics

Foundry provides near real-time metrics for functions, actions, and AIP Logic resources. You can access these metrics through [Ontology Manager](/docs/foundry/ontology-manager/overview/) or in [Workflow Lineage](/docs/foundry/workflow-lineage/overview/) by selecting the resource node for a given execution. These metrics give you visibility into the health and performance of your Ontology and AIP workflows over the last 30 days.

## Available metrics

The following metrics are available for each resource type:

* **Success/failure metrics:** Monitor the current status of your executions with success and failure counts. This enables rapid identification of issues and supports proactive troubleshooting. <br><br>
  ![Example of execution metrics for an AIP Logic resource in Workflow Lineage.](/docs/resources/foundry/aip-observability/logic-metric-in-wfl-executions.png) <br><br>
* **P95 duration metric:** Track the 95th percentile (P95) execution duration. This metric highlights the upper range of execution times, helping you detect performance bottlenecks and optimize workflows.

![Example of P95 duration metric for an AIP Logic resource in Workflow Lineage.](/docs/resources/foundry/aip-observability/logic-metric-in-wfl-p95.png)

All metrics are updated in near real-time using the latest data from the Foundry Telemetry Service (FTS).

## Resource-specific metrics

Each resource type has its own metrics page with details on available failure categories and how to access metrics:

* [Function metrics](/docs/foundry/functions/function-metrics/)
* [Action metrics](/docs/foundry/action-types/action-metrics/)
* [AIP Logic metrics](/docs/foundry/logic/logic-metrics/)

## Failure rate color mode in Workflow Lineage

The resource-specific metrics listed above show whether a single resource is failing, but you can also view how failures are distributed across an entire workflow. To do this, open the workflow as a graph in [Workflow Lineage](/docs/foundry/workflow-lineage/overview/), select the color legend, and choose **Failure rate** under **Health**. Nodes are then colored by the proportion of their runs that failed over a selected time window.

![A Workflow Lineage graph colored by failure rate, with failed run counts annotated on affected nodes.](/docs/resources/foundry/aip-observability/workflow-lineage-failure-rate.png)

### Nodes included in the failure rate color mode

The failure rate color mode applies to nodes that report execution metrics: action types, functions, and AIP Logic functions. Nodes that do not execute, such as object types, Workshop applications, language models, and datasets, keep their default color in this mode.

Automations are not yet supported. They do execute, but they do not report the execution metrics this color mode reads, so they appear as `No runs` even when they have run.

### Failure rate legend keys

The legend sorts nodes into four failure rate ranges, plus `No runs` and `No permission`. The rate is the proportion of executions in the selected time window that failed. Lower bounds are inclusive, so a resource at exactly 5% falls in `5-15% failure rate`.

`No runs` covers two cases: the resource had no executions in the selected time window, or the resource is not supported by this color mode.

Nodes with at least one failed run are annotated with their run counts, in the form `12/430 runs failed`. This separates a resource that failed 3 of 5 runs from one that failed 300 of 500.

### Select a time window

Use the **Date range** selector in the color legend to set the window over which the failure rate is calculated. The default is **Past 4 hours**, and you can select either a provided duration option or a specific date range.

![The Date range selector in the Failure rate color legend, showing the available duration options.](/docs/resources/foundry/aip-observability/workflow-lineage-failure-rate-date-range.png)

:::callout{theme="warning"}
The longest window you can select for the failure rate color mode is one day, which is shorter than the 30-day retention that applies to metrics elsewhere. To review failure counts over a longer period, use the per-resource metrics or [execution history](/docs/foundry/aip-observability/run-history/) instead.
:::

Coloring refreshes approximately once a minute while the graph is open in a visible tab. If you select a duration such as the past four hours, that window moves forward with each refresh. A specific date range will remain where you set it.

### Failure rate and permissions

Resources you cannot view metrics for are colored with the `No permission` key rather than being excluded from the graph. This lets you tell the difference between a resource that is healthy and one whose health you cannot see. Viewer [permissions](#permissions) are required to view the failure rate color mode.

## Permissions

To view metrics, you must be a `viewer` on the resource. For more details, see the [log permissions](/docs/foundry/aip-observability/log-permissioning/) page.

## Related resources

* **[Execution history](/docs/foundry/aip-observability/run-history/):** View a complete history of executions over the past 30 days.
* **[Observability Chart widget](/docs/foundry/workshop-widgets/observability-chart/):** Embed metrics in a [Workshop](/docs/foundry/workshop/overview/) application to build operational dashboards.
* **[Function monitoring](/docs/foundry/functions/monitoring/):** Set up alerts for function performance and failure rates.
* **[Action monitoring](/docs/foundry/action-types/monitoring/):** Configure monitoring rules for action performance and reliability.
* **[Workflow Lineage color legend](/docs/foundry/workflow-lineage/getting-started/#color-legend-options):** Review the other color modes available for inspecting a workflow graph.
