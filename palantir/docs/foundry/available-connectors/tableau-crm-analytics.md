---
title: "Documentation | Available connectors > Tableau CRM Analytics"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/tableau-crm-analytics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Tableau CRM Analytics

<!-- BEGIN GENERATED:intro -->

The Tableau CRM Analytics connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Tableau CRM Analytics.

To create a new Tableau CRM Analytics source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Tableau CRM Analytics-specific configuration and networking. For the complete property reference, see the [official Tableau CRM Analytics driver documentation ↗](https://cdn.cdata.com/help/FSK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Tableau CRM Analytics connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`UseSandbox` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_UseSandbox.htm) | Mandatory | A boolean determining if the connection should be made to a Tableau CRM sandbox account. | `FALSE` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to Tableau CRM. | `OAuthJWT` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`InstanceURL` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_InstanceURL.htm) | Recommended | The URL of the Salesforce instance you want to use. | — |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OAuthJWTCert` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_OAuthJWTCert.htm) | Recommended | The JWT Certificate store. | — |
| [`OAuthJWTCertPassword` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_OAuthJWTCertPassword.htm) | Recommended | The password for the OAuth JWT certificate used to access a certificate store that requires a password. If the certificate store does not require a password, leave this property blank. | — |
| [`OAuthJWTCertType` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_OAuthJWTCertType.htm) | Recommended | The type of key store containing the JWT Certificate. | `PFXBLOB` |
| [`OAuthJWTIssuer` ↗](https://cdn.cdata.com/help/FSK/jdbc/RSBTableauCRM_p_OAuthJWTIssuer.htm) | Recommended | The issuer of the Java Web Token. | `{OAuthConsumerKey}` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<InstanceURL> | Always. Returned by Salesforce when authenticating; can be set with InstanceURL property when `InitiateOAuth=OFF` |
| login.salesforce.com | If `UseSandbox=FALSE` and Subdomain blank |
| test.salesforce.com  | If `UseSandbox=TRUE` |
| \<Subdomain>.cloudforce.com | Subdomain connection property is used for custom branded authentication pages |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
