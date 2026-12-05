---
title: "Documentation | Available connectors > Presto"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/presto/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Presto

<!-- BEGIN GENERATED:intro -->

The Presto connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Presto.

To create a new Presto source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Presto-specific configuration and networking. For the complete property reference, see the [official Presto driver documentation ↗](https://cdn.cdata.com/help/ORK/jdbc/pg_connectionj.htm).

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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/ORK/jdbc/RSBPresto_p_AuthScheme.htm) | Mandatory | The scheme used for authentication. Accepted entries are None, Basic, Kerberos and LDAP. None is the default. | `None` |
| [`PrestoKind` ↗](https://cdn.cdata.com/help/ORK/jdbc/RSBPresto_p_PrestoKind.htm) | Mandatory | Indicates whether the connected instance is Trino or not. | `Presto` |
| [`Server` ↗](https://cdn.cdata.com/help/ORK/jdbc/RSBPresto_p_Server.htm) | Mandatory | The host name or IP address of the Presto REST server. | `{serverAddress}` |
| [`UseSSL` ↗](https://cdn.cdata.com/help/ORK/jdbc/RSBPresto_p_UseSSL.htm) | Mandatory | Indicates whether SSL is enabled. | `TRUE` |
| [`Port` ↗](https://cdn.cdata.com/help/ORK/jdbc/RSBPresto_p_Port.htm) | Recommended | The port for the Presto REST server. | `8080` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | Always. Server and Port connection property. Default `Port=8080` |
| \<KerberosKDC>:88 | If `AuthScheme=Kerberos` |
| \<KerberosServiceKDC>:88 | If `AuthScheme=Kerberos` and Kerberos topology uses multiple realms |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
