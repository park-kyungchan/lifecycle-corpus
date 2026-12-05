---
title: "Documentation | Available connectors > Greenplum"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/greenplum/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Greenplum

<!-- BEGIN GENERATED:intro -->

The Greenplum connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Greenplum.

To create a new Greenplum source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Greenplum-specific configuration and networking. For the complete property reference, see the [official Greenplum driver documentation ↗](https://cdn.cdata.com/help/SGK/jdbc/pg_connectionj.htm).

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
| [`Password` ↗](https://cdn.cdata.com/help/SGK/jdbc/RSBGreenplum_p_Password.htm) | Mandatory | Specifies the password of the authenticating user account. | — |
| [`Server` ↗](https://cdn.cdata.com/help/SGK/jdbc/RSBGreenplum_p_Server.htm) | Mandatory | The host name or IP address of the server. | `{serverAddress}` |
| [`User` ↗](https://cdn.cdata.com/help/SGK/jdbc/RSBGreenplum_p_User.htm) | Mandatory | Specifies the user ID of the authenticating Greenplum user account. | — |
| [`UseSSL` ↗](https://cdn.cdata.com/help/SGK/jdbc/RSBGreenplum_p_UseSSL.htm) | Mandatory | This field sets whether SSL is enabled. | `TRUE` |
| [`Database` ↗](https://cdn.cdata.com/help/SGK/jdbc/RSBGreenplum_p_Database.htm) | Recommended | The name of the Greenplum database. | — |
| [`Port` ↗](https://cdn.cdata.com/help/SGK/jdbc/RSBGreenplum_p_Port.htm) | Recommended | The port number of the Greenplum server. | `5432` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | Always |
| \<KerberosKDC>:88 | If `AuthScheme=Negotiate` |
| \<KerberosServiceKDC>:88 | If `AuthScheme=Negotiate` and Kerberos topology uses multiple realms |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
