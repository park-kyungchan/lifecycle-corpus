---
title: "Documentation | Available connectors > Reckon"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/reckon/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Reckon

<!-- BEGIN GENERATED:intro -->

The Reckon connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Reckon.

To create a new Reckon source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Reckon-specific configuration and networking. For the complete property reference, see the [official Reckon driver documentation ↗](https://cdn.cdata.com/help/BAK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Reckon connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`Password` ↗](https://cdn.cdata.com/help/BAK/jdbc/RSBQuickBooks_p_Password.htm) | Mandatory | Specifies the password required to authenticate with the Reckon Gateway. | — |
| [`URL` ↗](https://cdn.cdata.com/help/BAK/jdbc/RSBQuickBooks_p_URL.htm) | Mandatory | Specifies the URL where the Reckon Gateway is running. This is the endpoint the driver uses to communicate with Reckon Desktop. | `http://localhost:8166` |
| [`User` ↗](https://cdn.cdata.com/help/BAK/jdbc/RSBQuickBooks_p_User.htm) | Mandatory | Specifies the username required to authenticate the connection to the Reckon Gateway. | — |
| [`ApplicationName` ↗](https://cdn.cdata.com/help/BAK/jdbc/RSBQuickBooks_p_ApplicationName.htm) | Recommended | Specifies the name of the application connecting to Reckon. | `CData Reckon Connector` |
| [`CompanyFile` ↗](https://cdn.cdata.com/help/BAK/jdbc/RSBQuickBooks_p_CompanyFile.htm) | Recommended | Specifies the Reckon company file the provider uses during the connection. | — |
| [`SSLServerCert` ↗](https://cdn.cdata.com/help/BAK/jdbc/RSBQuickBooks_p_SSLServerCert.htm) | Recommended | Specifies the certificate to be accepted from the server when connecting using TLS/SSL. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property - Address and Port of the host machine running the CData QuickBooks Gateway |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
