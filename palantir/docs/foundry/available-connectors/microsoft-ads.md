---
title: "Documentation | Available connectors > Microsoft Ads"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-ads/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Ads

<!-- BEGIN GENERATED:intro -->

The Microsoft Ads connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Ads.

To create a new Microsoft Ads source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Ads-specific configuration and networking. For the complete property reference, see the [official Microsoft Ads driver documentation ↗](https://cdn.cdata.com/help/EZK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Microsoft Ads connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |
| [OAuth 2.0 authentication](#oauth-20-authentication) | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`CustomerId` ↗](https://cdn.cdata.com/help/EZK/jdbc/RSBBingAds_p_CustomerId.htm) | Mandatory | CustomerId of the currently authenticated user. | — |
| [`DeveloperToken` ↗](https://cdn.cdata.com/help/EZK/jdbc/RSBBingAds_p_DeveloperToken.htm) | Mandatory | DeveloperToken of the currently authenticated user. | — |
| [`AccountId` ↗](https://cdn.cdata.com/help/EZK/jdbc/RSBBingAds_p_AccountId.htm) | Recommended | The id of the account that you want to get data for. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/EZK/jdbc/RSBBingAds_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/EZK/jdbc/RSBBingAds_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/EZK/jdbc/RSBBingAds_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| bingads.microsoft.com | Always |
| api.bingads.com | Always |
| clientcenter.api.bingads.microsoft.com | Always |
| login.microsoftonline.com | Always |
| campaign.api.bingads.microsoft.com | If `UseSandbox=False` |
| clientcenter.api.bingads.microsoft.com | If `UseSandbox=False` |
| adinsight.api.bingads.microsoft.com | If `UseSandbox=False` |
| reporting.api.bingads.microsoft.com | If `UseSandbox=False` |
| campaign.api.sandbox.bingads.microsoft.com | If `UseSandbox=True` |
| clientcenter.api.sandbox.bingads.microsoft.com | If `UseSandbox=True` |
| adinsight.api.sandbox.bingads.microsoft.com | If `UseSandbox=True` |
| reporting.api.sandbox.bingads.microsoft.com | If `UseSandbox=True` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
