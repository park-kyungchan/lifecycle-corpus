---
title: "Documentation | SAP applications > SAP Business One"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/sap-business-one/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SAP Business One

<!-- BEGIN GENERATED:intro -->

The SAP Business One connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for SAP Business One.

To create a new SAP Business One source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for SAP Business One-specific configuration and networking. For the complete property reference, see the [official SAP Business One driver documentation ↗](https://cdn.cdata.com/help/FVK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The SAP Business One connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`CompanyDB` ↗](https://cdn.cdata.com/help/FVK/jdbc/RSBSAPBusinessOne_p_CompanyDB.htm) | Mandatory | Your SAP Business One company database. | — |
| [`Password` ↗](https://cdn.cdata.com/help/FVK/jdbc/RSBSAPBusinessOne_p_Password.htm) | Mandatory | Specifies the password of the authenticating user account. | — |
| [`URL` ↗](https://cdn.cdata.com/help/FVK/jdbc/RSBSAPBusinessOne_p_URL.htm) | Mandatory | URL to the SAP Business One Service Layer root. For example, http://localhost:50000/b1s/v1. | `https://{serverAddress}:{port}/b1s/v{version}` |
| [`User` ↗](https://cdn.cdata.com/help/FVK/jdbc/RSBSAPBusinessOne_p_User.htm) | Mandatory | Specifies the user ID of the authenticating SAP Business One user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property; default format `URL='http://[server]:[port]/b1s/[version]'` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
