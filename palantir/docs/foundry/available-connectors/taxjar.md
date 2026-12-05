---
title: "Documentation | Available connectors > TaxJar"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/taxjar/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# TaxJar

<!-- BEGIN GENERATED:intro -->

The TaxJar connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for TaxJar.

To create a new TaxJar source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for TaxJar-specific configuration and networking. For the complete property reference, see the [official TaxJar driver documentation ↗](https://cdn.cdata.com/help/JTK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The TaxJar connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`APIKey` ↗](https://cdn.cdata.com/help/JTK/jdbc/RSBTaxJar_p_APIKey.htm) | Mandatory | The APIKey obtained from the TaxJar UI. | — |
| [`UseSandbox` ↗](https://cdn.cdata.com/help/JTK/jdbc/RSBTaxJar_p_UseSandbox.htm) | Recommended | Whether to connect to the sandbox environment or not. | `FALSE` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.taxjar.com | If `UseSandbox=FALSE` (default) |
| api.sandbox.taxjar.com | If `UseSandbox=TRUE` |

<!-- END GENERATED:networking -->
