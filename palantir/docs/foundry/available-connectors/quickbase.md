---
title: "Documentation | Available connectors > Quickbase"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/quickbase/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Quickbase

<!-- BEGIN GENERATED:intro -->

The Quickbase connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Quickbase.

To create a new Quickbase source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Quickbase-specific configuration and networking. For the complete property reference, see the [official Quickbase driver documentation ↗](https://cdn.cdata.com/help/GUK/jdbc/pg_connectionj.htm).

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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/GUK/jdbc/RSBQuickBase_p_AuthScheme.htm) | Mandatory | The type of authentication to use when connecting to Quickbase. | `Basic` |
| [`Domain` ↗](https://cdn.cdata.com/help/GUK/jdbc/RSBQuickBase_p_Domain.htm) | Mandatory | Your Quickbase domain name. | `myDomain.quickbase.com` |
| [`ApplicationToken` ↗](https://cdn.cdata.com/help/GUK/jdbc/RSBQuickBase_p_ApplicationToken.htm) | Recommended | The application token used to authenticate the user. | — |
| [`Password` ↗](https://cdn.cdata.com/help/GUK/jdbc/RSBQuickBase_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`User` ↗](https://cdn.cdata.com/help/GUK/jdbc/RSBQuickBase_p_User.htm) | Recommended | Specifies the user ID of the authenticating Quickbase user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Domain> | Always. Domain connection property |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
