---
title: "Documentation | Available connectors > Google Campaign Manager"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/google-campaign-manager/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Google Campaign Manager

<!-- BEGIN GENERATED:intro -->

The Google Campaign Manager connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Google Campaign Manager.

To create a new Google Campaign Manager source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Google Campaign Manager-specific configuration and networking. For the complete property reference, see the [official Google Campaign Manager driver documentation ↗](https://cdn.cdata.com/help/EPK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Google Campaign Manager connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`ProfileID` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_ProfileID.htm) | Mandatory | The DFA Profile ID. If not specified, the first Profile returned from the UserProfiles service will be used. | — |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to Google Campaign Manager 360. | `OAuthJWT` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OAuthJWTCert` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_OAuthJWTCert.htm) | Recommended | The JWT Certificate store. | — |
| [`OAuthJWTCertType` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_OAuthJWTCertType.htm) | Recommended | The type of key store containing the JWT Certificate. | `GOOGLEJSONBLOB` |
| [`OAuthJWTSubject` ↗](https://cdn.cdata.com/help/EPK/jdbc/RSBDoubleClickCM_p_OAuthJWTSubject.htm) | Recommended | The user subject for which the application is requesting delegated access. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| ads.google.com | Always |
| admanager.google.com | Always |
| accounts.google.com | Always. Used for OAuth |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
