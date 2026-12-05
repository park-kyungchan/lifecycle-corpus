---
title: "Documentation | Available connectors > Apache HBase"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/apache-hbase/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Apache HBase

<!-- BEGIN GENERATED:intro -->

The Apache HBase connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Apache HBase.

To create a new Apache HBase source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Apache HBase-specific configuration and networking. For the complete property reference, see the [official Apache HBase driver documentation ↗](https://cdn.cdata.com/help/RHK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Apache HBase connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`Server` ↗](https://cdn.cdata.com/help/RHK/jdbc/RSBApachehbase_p_Server.htm) | Mandatory | The host name, IP address, or URL of the Apache HBase REST server. | `https://{serverAddress}` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/RHK/jdbc/RSBApachehbase_p_AuthScheme.htm) | Recommended | The scheme used for authentication. Accepted entries are None, Basic, and Negotiate (Kerberos). None is the default. | `Basic` |
| [`Password` ↗](https://cdn.cdata.com/help/RHK/jdbc/RSBApachehbase_p_Password.htm) | Recommended | The password used to authenticate to Apache HBase. | — |
| [`Port` ↗](https://cdn.cdata.com/help/RHK/jdbc/RSBApachehbase_p_Port.htm) | Recommended | The port for the Apache HBase REST (Stargate) server. | `8080` |
| [`User` ↗](https://cdn.cdata.com/help/RHK/jdbc/RSBApachehbase_p_User.htm) | Recommended | The user who is authenticating to Apache HBase. | — |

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
