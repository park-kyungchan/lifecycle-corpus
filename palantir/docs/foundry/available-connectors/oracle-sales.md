---
title: "Documentation | Available connectors > Oracle Sales"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/oracle-sales/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Oracle Sales

<!-- BEGIN GENERATED:intro -->

The Oracle Sales connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Oracle Sales.

To create a new Oracle Sales source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Oracle Sales-specific configuration and networking. For the complete property reference, see the [official Oracle Sales driver documentation ↗](https://cdn.cdata.com/help/EOK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`HostURL` ↗](https://cdn.cdata.com/help/EOK/jdbc/RSBOracleSalesCloud_p_HostURL.htm) | Mandatory | The URL to the Oracle Sales server used for logging in. | `https://my.host.oraclecloud.com` |
| [`Password` ↗](https://cdn.cdata.com/help/EOK/jdbc/RSBOracleSalesCloud_p_Password.htm) | Mandatory | Specifies the password of the authenticating user account. | — |
| [`Username` ↗](https://cdn.cdata.com/help/EOK/jdbc/RSBOracleSalesCloud_p_Username.htm) | Mandatory | The username of the Oracle Sales account used to authenticate to the server. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<HostURL> | Always. HostURL connection property |

<!-- END GENERATED:networking -->
