---
title: "Documentation | Available connectors > MarkLogic"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/marklogic/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# MarkLogic

<!-- BEGIN GENERATED:intro -->

The MarkLogic connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for MarkLogic.

To create a new MarkLogic source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for MarkLogic-specific configuration and networking. For the complete property reference, see the [official MarkLogic driver documentation ↗](https://cdn.cdata.com/help/OMK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The MarkLogic connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`Password` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_Password.htm) | Mandatory | Specifies the password of the authenticating user account. | — |
| [`Server` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_Server.htm) | Mandatory | The address of the MarkLogic server to which you are connecting. | — |
| [`User` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_User.htm) | Mandatory | Specifies the user ID of the authenticating MarkLogic user account. | — |
| [`UseSSL` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_UseSSL.htm) | Mandatory | This field sets whether SSL is enabled. | `TRUE` |
| [`API` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_API.htm) | Recommended | Specifies the API which will be used by the provider to query data. | `REST` |
| [`Database` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_Database.htm) | Recommended | The name of the MarkLogic database to connect to. | — |
| [`Port` ↗](https://cdn.cdata.com/help/OMK/jdbc/RSBMarkLogic_p_Port.htm) | Recommended | The ODBC Server port for the MarkLogic. | `8000` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | Always |

<!-- END GENERATED:networking -->
