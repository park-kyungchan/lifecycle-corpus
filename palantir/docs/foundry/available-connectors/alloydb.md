---
title: "Documentation | Available connectors > AlloyDB"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/alloydb/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# AlloyDB

<!-- BEGIN GENERATED:intro -->

The AlloyDB connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for AlloyDB.

To create a new AlloyDB source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for AlloyDB-specific configuration and networking. For the complete property reference, see the [official AlloyDB driver documentation ↗](https://cdn.cdata.com/help/KYK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The AlloyDB connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_AuthScheme.htm) | Mandatory | The scheme used for authentication. Accepted entries are Password, OAuth. | `Password` |
| [`Password` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_Password.htm) | Mandatory | Specifies the password of the authenticating user account. | — |
| [`Server` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_Server.htm) | Mandatory | The host name or IP address of the server. | `{serverAddress}` |
| [`User` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_User.htm) | Mandatory | Specifies the user ID of the authenticating AlloyDB user account. | — |
| [`UseSSL` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_UseSSL.htm) | Mandatory | This field sets whether SSL is enabled. | `TRUE` |
| [`Database` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_Database.htm) | Recommended | The name of the AlloyDB database. | — |
| [`Port` ↗](https://cdn.cdata.com/help/KYK/jdbc/RSBAlloydb_p_Port.htm) | Recommended | The port number of the AlloyDB server. | `5432` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | Always. Server and Port connection properties |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
