---
title: "Documentation | Available connectors > Microsoft Bing"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-bing/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Bing

<!-- BEGIN GENERATED:intro -->

The Microsoft Bing connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Bing.

To create a new Microsoft Bing source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Bing-specific configuration and networking. For the complete property reference, see the [official Microsoft Bing driver documentation ↗](https://cdn.cdata.com/help/BMK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Microsoft Bing connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`APIKey` ↗](https://cdn.cdata.com/help/BMK/jdbc/RSBBing_p_APIKey.htm) | Mandatory | The Bing Search API key. | — |
| [`APIVersion` ↗](https://cdn.cdata.com/help/BMK/jdbc/RSBBing_p_APIVersion.htm) | Recommended | Specify the Microsoft Bing API version to connect with. | `V7` |
| [`Domain` ↗](https://cdn.cdata.com/help/BMK/jdbc/RSBBing_p_Domain.htm) | Recommended | Specify the Microsoft Bing domain to connect with. | `Bing` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.\<Domain>.microsoft.com | Always |

<!-- END GENERATED:networking -->
