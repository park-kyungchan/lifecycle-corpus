---
title: "Documentation | Available connectors > Authorize.Net"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/authorize-net/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Authorize.Net

<!-- BEGIN GENERATED:intro -->

The Authorize.Net connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Authorize.Net.

To create a new Authorize.Net source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Authorize.Net-specific configuration and networking. For the complete property reference, see the [official Authorize.Net driver documentation ↗](https://cdn.cdata.com/help/CWK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Authorize.Net connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |
| [Table exports](#table-exports) | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`LoginID` ↗](https://cdn.cdata.com/help/CWK/jdbc/RSBAuthorizeNet_p_LoginID.htm) | Mandatory | The Authorize.net Login Id. | — |
| [`TransactionKey` ↗](https://cdn.cdata.com/help/CWK/jdbc/RSBAuthorizeNet_p_TransactionKey.htm) | Mandatory | The Authorize.net transaction key. | — |
| [`UseSandbox` ↗](https://cdn.cdata.com/help/CWK/jdbc/RSBAuthorizeNet_p_UseSandbox.htm) | Recommended | A boolean indicating if you are using a Sandbox account. The provider makes requests to the production environment by default. | `FALSE` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.authorize.net | If `UseSandbox=FALSE` |
| apitest.authorize.net | If `UseSandbox=TRUE` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
