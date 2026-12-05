---
title: "Documentation | Available connectors > Redis"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/redis/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Redis

<!-- BEGIN GENERATED:intro -->

The Redis connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Redis.

To create a new Redis source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Redis-specific configuration and networking. For the complete property reference, see the [official Redis driver documentation ↗](https://cdn.cdata.com/help/EIK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| [Table exports](#table-exports) | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`AuthScheme` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_AuthScheme.htm) | Mandatory | The authentication mechanism that the provider will use to authenticate with Redis. | `Password` |
| [`Server` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_Server.htm) | Mandatory | The host name or IP address of the server hosting the Redis instance. | `{serverAddress}` |
| [`UseSSL` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_UseSSL.htm) | Mandatory | This field sets whether SSL is enabled. | `TRUE` |
| [`EnableCluster` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_EnableCluster.htm) | Recommended | This field sets whether the Redis Cluster Mode is enabled. | `FALSE` |
| [`LogicalDatabase` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_LogicalDatabase.htm) | Recommended | The index of the Redis Logical Database. | `0` |
| [`Password` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_Password.htm) | Recommended | The password used to authenticate with Redis. | — |
| [`Port` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_Port.htm) | Recommended | The port for the Redis database. | `6379` |
| [`ReplicaSet` ↗](https://cdn.cdata.com/help/EIK/jdbc/RSBRedis_p_ReplicaSet.htm) | Recommended | This property allows you to specify multiple servers in addition to the one configured in Server and Port . Specify both a server name and port; separate servers with a comma. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | Server and Port connection properties; default `Port=6379` |
| \<SSHServer>:\<SSHPort> | If `UseSSH=TRUE,` default `SSHPort=22` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
