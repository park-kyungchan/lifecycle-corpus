---
title: "Documentation | Available connectors > Reckon Accounts Hosted"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/reckon-accounts-hosted/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Reckon Accounts Hosted

<!-- BEGIN GENERATED:intro -->

The Reckon Accounts Hosted connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Reckon Accounts Hosted.

To create a new Reckon Accounts Hosted source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Reckon Accounts Hosted-specific configuration and networking. For the complete property reference, see the [official Reckon Accounts Hosted driver documentation ↗](https://cdn.cdata.com/help/KHK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Reckon Accounts Hosted connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |
| [OAuth 2.0 authentication](#oauth-20-authentication) | 🟡 Beta |
| [Table exports](#table-exports) | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`Password` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_Password.htm) | Mandatory | The company file's password. | — |
| [`SubscriptionKey` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_SubscriptionKey.htm) | Mandatory | The subscription key used to authenticate to Reckon Accounts Hosted. | — |
| [`User` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_User.htm) | Mandatory | The company file's username. | — |
| [`CompanyFile` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_CompanyFile.htm) | Recommended | The path to the company file. | — |
| [`CountryVersion` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_CountryVersion.htm) | Recommended | To connect to a Hosted company file, you will need to pass the appropriate value in the CountryVersion. | `2021.R2.AU` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/KHK/jdbc/RSBReckonAccountsHosted_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.reckon.com | Always |
| identity.reckon.com | Always |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
