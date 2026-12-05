---
title: "Documentation | Settings > Performance and compute profiling"
source_url: "https://www.palantir.com/docs/foundry/workshop/performance-profiler/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Performance and compute profiling

Use the **Profiler** panel in Workshop to inspect module load times or the compute usage reported for widgets and variables. Load-time profiling measures elapsed time; compute profiling reports [compute-seconds](/docs/foundry/resource-management/usage-types/#compute-second). Use the mode that matches the behavior you want to investigate.

## Performance monitoring

To inspect load times:

1. Open your module in Edit mode.
2. Open the **Profiler** tab.
3. Select **Inspect load time**.

![The Profiler panel before starting a load-time session.](/docs/resources/foundry/workshop/settings-performance-profiler-start.png)

Workshop reloads the browser page to record loading from the start of the session. A banner indicates that Profiler mode is active.

![A Workshop module recording load events in Profiler mode.](/docs/resources/foundry/workshop/settings-performance-profiler-on.png)

The **Page Load Analysis** panel displays:

* **Total load time:** The module's load time in seconds.
* **Timeline:** When widgets and variables load or reload.
* **Component breakdown:** Load times for individual widgets and variables.

Navigate to other pages or overlays, submit actions, or trigger events to capture additional load and reload events. Variables can load only when needed by a widget or layout, so the initial results may not include every variable in the module. See [lazy variable loading](/docs/foundry/workshop/concepts-variables/#lazy-variable-loading).

Search by widget or variable name, filter to a page or overlay, or use **Sort by** to order results by **Start time** or **Duration**. Select an entry to inspect the corresponding widget or variable. Select **Clear** to remove the captured events and continue recording.

## Compute monitoring

:::callout{theme="neutral" title="Beta"}
Compute profiling is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

To inspect compute usage, open the **Profiler** tab in Edit mode and select **Inspect compute usage**. If a profiling session is already active, [exit it](#exit-profiler-mode) first.

![The Profiler panel with the option to inspect compute usage.](/docs/resources/foundry/workshop/settings-compute-profiler-start.png)

Workshop reloads the browser page and opens **Compute Usage Analysis**. Interact with the module to record the compute usage reported by requests for widgets and variables.

![A Workshop module starting a compute profiling session.](/docs/resources/foundry/workshop/settings-compute-profiler-on.png)

The panel displays **Total compute-seconds** for the session and a breakdown by widget and variable. You can search by name, filter to a page or overlay, select an entry to inspect it, or select **Clear** to reset the recorded events.

Compute profiling does not currently include function calls, action submissions, or derived property computations. The total therefore does not represent all compute consumed by the module. Compute reporting also makes the module load significantly more slowly; use **Inspect load time** when investigating load-time performance.

For how Ontology queries consume compute, see [compute usage with Ontology queries](/docs/foundry/ontologies/query-compute-usage/). To investigate usage across resources and time periods, use the [Resource Management application](/docs/foundry/resource-management/overview/). Workshop's separate [usage metrics](/docs/foundry/workshop/usage-metrics/) report action submissions and layout views, rather than compute-seconds.

## Exit profiler mode

Select **Exit** at the top of the panel or **Exit profiler mode** in the banner. Workshop reloads the browser page and returns to the editor. You can then start a session in the other profiling mode.

## Investigate expensive loads and repeated queries

Use the results to identify a widget or variable to investigate, then review the relevant configuration:

* [Widget display optimization](/docs/foundry/workshop/widget-display-optimization/) controls when widgets load and refresh.
* [Variable recompute behavior](/docs/foundry/workshop/variable-recompute/) controls when supported variable definitions are recalculated. Use the [variable lineage graph](/docs/foundry/workshop/concepts-variables/#variable-lineage-graph) to inspect dependencies.
* [Auto-refresh](/docs/foundry/workshop/auto-refresh/) can trigger additional data loads and variable recalculations.

If an expected component is missing, navigate to the page or overlay that uses it and trigger the interaction that loads it. Object set and object set filter variables are not listed as separate variable entries in the results; inspect the widgets and other variables that use them.
