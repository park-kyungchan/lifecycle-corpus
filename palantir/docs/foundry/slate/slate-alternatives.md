---
title: "Documentation | Slate [Legacy] > Slate alternatives"
source_url: "https://www.palantir.com/docs/foundry/slate/slate-alternatives/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Slate alternatives

Slate is in the [legacy](/docs/foundry/platform-overview/development-life-cycle/) phase of development. Existing Slate applications continue to run with full support, and you do not need to migrate them. For new applications, the tools on this page cover the ways Slate is most commonly used. Each covers part of what Slate does, and none is a one-to-one replacement.

For questions about legacy status, see the [Slate FAQ](/docs/foundry/slate/faq/#legacy-status). For an overview of all application building tools, see [Use case development](/docs/foundry/app-building/overview/).

## Alternatives by use case

| Use case | Alternatives |
| --- | --- |
| Operational applications | [Workshop](/docs/foundry/workshop/overview/) |
| Interactive dashboards | [Workshop](/docs/foundry/workshop/overview/), [Quiver dashboards](/docs/foundry/quiver/dashboards-overview/), or [Contour dashboards](/docs/foundry/contour/dashboards-overview/) |
| Custom interfaces built with code | [OSDK React applications](/docs/foundry/ontology-sdk-react-applications/overview/), or [custom widgets](/docs/foundry/custom-widgets/overview/) embedded in Workshop |
| Applications generated from a natural language description | [Pilot](/docs/foundry/pilot/overview/) |
| Python or R applications | [Code Workspaces applications](/docs/foundry/app-building/overview/#code-workspaces-applications) built with Streamlit, Dash, or Shiny® |
| Applications for users without Foundry accounts | [Consumer mode](/docs/foundry/consumer-mode/overview/) |
| Application logic and writeback | [Functions](/docs/foundry/functions/overview/) and [Actions](/docs/foundry/action-types/overview/) |

## Alternatives by data source

| Slate data source | Alternatives |
| --- | --- |
| Foundry (Postgres sync) | Object types in the [Ontology](/docs/foundry/ontology/overview/), read through Workshop or the [Ontology SDK](/docs/foundry/ontology-sdk/overview/) |
| SQL | [Batch syncs](/docs/foundry/data-connection/set-up-sync/) or [virtual tables](/docs/foundry/data-integration/virtual-tables/) to bring external tables into Foundry; [Ontology SQL functions (beta)](/docs/foundry/sql-warehousing/sql-functions/) to run parameterized SQL over objects from Workshop, Actions, or the Ontology SDK; the [SQL REST API](/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-sql-query/) to run SQL from custom applications |
| HTTP JSON | [API calls from functions](/docs/foundry/functions/api-calls/) to read from external systems; [webhooks](/docs/foundry/data-connection/webhooks-overview/) to write to them from Actions |
| API Gateway | The [Ontology SDK](/docs/foundry/ontology-sdk/overview/), [Functions](/docs/foundry/functions/overview/), and [custom endpoints (beta)](/docs/foundry/custom-endpoints/overview/) |

If an alternative does not yet cover something your Slate application relies on, contact Palantir Support to submit a feature request.
