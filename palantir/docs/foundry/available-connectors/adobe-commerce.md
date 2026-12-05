---
title: "Documentation | Available connectors > Adobe Commerce"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/adobe-commerce/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Adobe Commerce

<!-- BEGIN GENERATED:intro -->

The Adobe Commerce connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Adobe Commerce.

To create a new Adobe Commerce source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Adobe Commerce-specific configuration and networking. For the complete property reference, see the [official Adobe Commerce driver documentation ↗](https://cdn.cdata.com/help/BZK/jdbc/pg_connectionj.htm).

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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/BZK/jdbc/RSBMagento_p_AuthScheme.htm) | Mandatory | The type of authentication to use when connecting to AdobeCommerce 2.x. | `Basic` |
| [`URL` ↗](https://cdn.cdata.com/help/BZK/jdbc/RSBMagento_p_URL.htm) | Mandatory | Set the URL to the HTTP or HTTPS endpoint of your AdobeCommerce system. For example, https://adobecommercehost/. | `https://myadobecommercehost` |
| [`AccessToken` ↗](https://cdn.cdata.com/help/BZK/jdbc/RSBMagento_p_AccessToken.htm) | Recommended | The AdobeCommerce Access Token. | — |
| [`StoreCode` ↗](https://cdn.cdata.com/help/BZK/jdbc/RSBMagento_p_StoreCode.htm) | Recommended | Specifies the code of the store against which the API requests are executed. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
