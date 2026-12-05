---
title: "Documentation | Available connectors > Microsoft Dynamics NAV"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-dynamics-nav/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Dynamics NAV

<!-- BEGIN GENERATED:intro -->

The Microsoft Dynamics NAV connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Dynamics NAV.

To create a new Microsoft Dynamics NAV source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Dynamics NAV-specific configuration and networking. For the complete property reference, see the [official Microsoft Dynamics NAV driver documentation ↗](https://cdn.cdata.com/help/CNK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Microsoft Dynamics NAV connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`ServerInstance` ↗](https://cdn.cdata.com/help/CNK/jdbc/RSBDynamicsNAV_p_ServerInstance.htm) | Mandatory | The instance of the Dynamics NAV server. For example, DynamicsNAV71. | `DynamicsNAV71` |
| [`URL` ↗](https://cdn.cdata.com/help/CNK/jdbc/RSBDynamicsNAV_p_URL.htm) | Mandatory | URL to the Microsoft Dynamics NAV server organization root. For example, http://MyServer:7048. | `https://{serverName}:{port}` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/CNK/jdbc/RSBDynamicsNAV_p_AuthScheme.htm) | Recommended | The scheme used for authentication. Accepted entries are NTLM, Basic, Digest, None, or Negotiate. Negotiate is the default option. | `Negotiate` |
| [`Company` ↗](https://cdn.cdata.com/help/CNK/jdbc/RSBDynamicsNAV_p_Company.htm) | Recommended | The company to submit queries against. For example, 'CRONUS Canada, Inc.'. | `CRONUS Canada, Inc.` |
| [`Password` ↗](https://cdn.cdata.com/help/CNK/jdbc/RSBDynamicsNAV_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`User` ↗](https://cdn.cdata.com/help/CNK/jdbc/RSBDynamicsNAV_p_User.htm) | Recommended | Specifies the user ID of the authenticating Microsoft Dynamics NAV user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property. Pattern: http://{server}:{port} |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
