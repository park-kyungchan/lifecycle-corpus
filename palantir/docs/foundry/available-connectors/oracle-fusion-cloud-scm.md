---
title: "Documentation | Available connectors > Oracle Fusion Cloud SCM"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/oracle-fusion-cloud-scm/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Oracle Fusion Cloud SCM

<!-- BEGIN GENERATED:intro -->

The Oracle Fusion Cloud SCM connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Oracle Fusion Cloud SCM.

To create a new Oracle Fusion Cloud SCM source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Oracle Fusion Cloud SCM-specific configuration and networking. For the complete property reference, see the [official Oracle Fusion Cloud SCM driver documentation ↗](https://cdn.cdata.com/help/KSM/jdbc/pg_connectionj.htm).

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
| [`Password` ↗](https://cdn.cdata.com/help/KSM/jdbc/RSBOracleSCM_p_Password.htm) | Mandatory | Specifies the authenticating user's password. | — |
| [`URL` ↗](https://cdn.cdata.com/help/KSM/jdbc/RSBOracleSCM_p_URL.htm) | Mandatory | The URL of the Oracle Fusion Cloud SCM account that you want to connect to. Typically, this is the URL of your Oracle Cloud service. | `https://servername.fa.us2.oraclecloud.com` |
| [`User` ↗](https://cdn.cdata.com/help/KSM/jdbc/RSBOracleSCM_p_User.htm) | Mandatory | Specifies the authenticating user's user ID. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
