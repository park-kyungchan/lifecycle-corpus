---
title: "Documentation | Available connectors > Adobe Analytics"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/adobe-analytics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Adobe Analytics

<!-- BEGIN GENERATED:intro -->

The Adobe Analytics connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Adobe Analytics.

To create a new Adobe Analytics source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Adobe Analytics-specific configuration and networking. For the complete property reference, see the [official Adobe Analytics driver documentation ↗](https://cdn.cdata.com/help/SCK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Adobe Analytics connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_AuthScheme.htm) | Mandatory | The type of authentication to use when connecting to Adobe Analytics. | `OAuth` |
| [`GlobalCompanyId` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_GlobalCompanyId.htm) | Mandatory | Your company identifier. If not set, the driver tries to automatically detect it. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OAuthJWTCert` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_OAuthJWTCert.htm) | Recommended | The JWT Certificate store. | — |
| [`OAuthJWTCertPassword` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_OAuthJWTCertPassword.htm) | Recommended | The password for the OAuth JWT certificate used to access a certificate store that requires a password. If the certificate store does not require a password, leave this property blank. | — |
| [`OAuthJWTCertType` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_OAuthJWTCertType.htm) | Recommended | The type of key store containing the JWT Certificate. | `PUBLIC_KEY_BLOB` |
| [`OAuthJWTIssuer` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_OAuthJWTIssuer.htm) | Recommended | The issuer of the Java Web Token. | — |
| [`RSID` ↗](https://cdn.cdata.com/help/SCK/jdbc/RSBAdobeAnalytics_p_RSID.htm) | Recommended | Your report suite identifier. If not set, the driver tries to automatically detect it. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| analytics.adobe.io | Always |
| ims-na1.adobelogin.com | Always. OAuth |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
