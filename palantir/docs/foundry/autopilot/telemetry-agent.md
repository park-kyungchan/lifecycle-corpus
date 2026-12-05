---
title: "Documentation | Autopilot > Telemetry Navigation Agent"
source_url: "https://www.palantir.com/docs/foundry/autopilot/telemetry-agent/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Telemetry Navigation Agent

The Telemetry Navigation Agent helps you investigate Autopilot executions using natural language. The agent analyzes the selected execution trace, summarizes what happened, and guides you to the spans and service logs most relevant to your question.

When opened, the agent performs an initial exploration of the trace and highlights useful starting points. You can then ask follow-up questions such as:

* Why did this execution fail?
* Which step took the longest?
* Explain the sequence of operations.
* Were there any warnings or errors?
* What happened during the LLM calls?

The agent can inspect relationships between spans, review service logs, identify failures and performance bottlenecks, and select relevant spans directly in the trace. For more complex investigations, the agent presents an interactive explanation that lets you move through important spans, inspect their severity and originating service, view related logs, and zoom the trace to the relevant activity.

:::callout{theme="warning"}
Always verify the explanation provided by the agent before making changes to production environments. Review the underlying trace and service logs before using the results to make operational decisions.
:::

## Use the agent

1. In the [**Automation events**](/docs/foundry/autopilot/automation-events/) tab, select an event to open its execution trace.
2. Open the **Agent** panel. <br><br>
   ![The Agent button opens the agent panel beside the execution trace.](/docs/resources/foundry/autopilot/autopilot_navigate_to_agent_new.png) <br><br>
3. Review the agent’s initial summary and suggested questions. <br><br>
   ![The Telemetry Agent panel displays an initial trace summary and suggested questions beside the execution trace and service logs.](/docs/resources/foundry/autopilot/autopilot_agent_new.png) <br><br>
4. Select a suggestion or enter your own question.
5. Follow the highlighted spans and explanations to investigate the execution.

:::callout{theme="neutral"}
The agent requires telemetry data for the selected execution and an available language model. If trace data is unavailable, the agent cannot analyze that execution.
:::
