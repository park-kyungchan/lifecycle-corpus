---
title: "Documentation | Available connectors > Microsoft Dynamics GP"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-dynamics-gp/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Dynamics GP

<!-- BEGIN GENERATED:intro -->

The Microsoft Dynamics GP connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Dynamics GP.

To create a new Microsoft Dynamics GP source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Dynamics GP-specific configuration and networking. For the complete property reference, see the [official Microsoft Dynamics GP driver documentation ↗](https://cdn.cdata.com/help/DPK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Microsoft Dynamics GP connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`CompanyId` ↗](https://cdn.cdata.com/help/DPK/jdbc/RSBDynamicsGP_p_CompanyId.htm) | Mandatory | The unique identifier of the company to access as a data source. | — |
| [`URL` ↗](https://cdn.cdata.com/help/DPK/jdbc/RSBDynamicsGP_p_URL.htm) | Mandatory | The URL of the Dynamics GP server. | `https://{servername}:{port}/Dynamics/GPService` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/DPK/jdbc/RSBDynamicsGP_p_AuthScheme.htm) | Recommended | The scheme used for authentication. Accepted entries are NTLM, Basic, Digest, None, and Negotiate. | `WSS` |
| [`Password` ↗](https://cdn.cdata.com/help/DPK/jdbc/RSBDynamicsGP_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`User` ↗](https://cdn.cdata.com/help/DPK/jdbc/RSBDynamicsGP_p_User.htm) | Recommended | Specifies the user ID of the authenticating Microsoft Dynamics GP user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property. Pattern: http://{server}:{port}/Dynamics/GPService |
| schemas.microsoft.com | Always |
| schemas.datacontract.org | Always |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
