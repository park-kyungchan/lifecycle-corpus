---
title: "Documentation | Available connectors > Google Search"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/google-search/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Google Search

<!-- BEGIN GENERATED:intro -->

The Google Search connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Google Search.

To create a new Google Search source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Google Search-specific configuration and networking. For the complete property reference, see the [official Google Search driver documentation ↗](https://cdn.cdata.com/help/BLK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Google Search connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`APIKey` ↗](https://cdn.cdata.com/help/BLK/jdbc/RSBGooglesearch_p_APIKey.htm) | Mandatory | Your key for the Custom Search API. | — |
| [`CustomSearchId` ↗](https://cdn.cdata.com/help/BLK/jdbc/RSBGooglesearch_p_CustomSearchId.htm) | Mandatory | The Id of the Custom Search engine. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| googleapis.com | Always |

<!-- END GENERATED:networking -->
