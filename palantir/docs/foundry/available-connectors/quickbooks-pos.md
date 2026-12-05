---
title: "Documentation | Available connectors > QuickBooks POS"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/quickbooks-pos/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# QuickBooks POS

<!-- BEGIN GENERATED:intro -->

The QuickBooks POS connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for QuickBooks POS.

To create a new QuickBooks POS source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for QuickBooks POS-specific configuration and networking. For the complete property reference, see the [official QuickBooks POS driver documentation ↗](https://cdn.cdata.com/help/DRJ/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The QuickBooks POS connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`Password` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_Password.htm) | Mandatory | A password for the CData QuickBooks Desktop Gateway connection. | — |
| [`URL` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_URL.htm) | Mandatory | The URL for the CData QuickBooks Desktop Gateway. For example, http://localhost:2080. | `http://localhost:8166` |
| [`User` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_User.htm) | Mandatory | A username for the CData QuickBooks Desktop Gateway connection (if required by the Desktop Gateway). | — |
| [`ApplicationName` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_ApplicationName.htm) | Recommended | The name of the developer's application. | — |
| [`CompanyFile` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_CompanyFile.htm) | Recommended | The name of the CompanyFile to open. | — |
| [`QBPOSPractice` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_QBPOSPractice.htm) | Recommended | Specifies whether to use practice mode within QuickBooks Point Of Sale. | `FALSE` |
| [`QBPOSVersion` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_QBPOSVersion.htm) | Recommended | The QuickBooks Point Of Sale software version. | `12` |
| [`QBPOSXMLVersion` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_QBPOSXMLVersion.htm) | Recommended | The version of QBPOSXML used in the outgoing message. | `3.0` |
| [`SSLServerCert` ↗](https://cdn.cdata.com/help/DRJ/jdbc/RSBQBPOS_p_SSLServerCert.htm) | Recommended | The certificate to be accepted from the server when connecting using TLS/SSL. | — |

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
