---
title: "Documentation | Available connectors > Sage 50 UK"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/sage-50-uk/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Sage 50 UK

<!-- BEGIN GENERATED:intro -->

The Sage 50 UK connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Sage 50 UK.

To create a new Sage 50 UK source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Sage 50 UK-specific configuration and networking. For the complete property reference, see the [official Sage 50 UK driver documentation ↗](https://cdn.cdata.com/help/CSK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Sage 50 UK connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/CSK/jdbc/RSBSage50UK_p_AuthScheme.htm) | Mandatory | The scheme used for authentication. Accepted entries are Basic, Digest, or None. | `Basic` |
| [`Password` ↗](https://cdn.cdata.com/help/CSK/jdbc/RSBSage50UK_p_Password.htm) | Mandatory | Specifies the password of the authenticating user account. | — |
| [`URL` ↗](https://cdn.cdata.com/help/CSK/jdbc/RSBSage50UK_p_URL.htm) | Mandatory | URL to the Sage 50 UK SData service. For example, http://MySite:5493/sdata/accounts50/GCRM/MyDatasetId/. | `https://MySite:5493/sdata/accounts50/GCRM/MyDatasetId/` |
| [`User` ↗](https://cdn.cdata.com/help/CSK/jdbc/RSBSage50UK_p_User.htm) | Mandatory | Specifies the user ID of the authenticating Sage 50 UK user account. | — |
| [`SSLServerCert` ↗](https://cdn.cdata.com/help/CSK/jdbc/RSBSage50UK_p_SSLServerCert.htm) | Recommended | Specifies the certificate to be accepted from the server when connecting using TLS/SSL. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property, example: http://MySite:5493/sdata/accounts50/GCRM/MyDatasetId/ |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
