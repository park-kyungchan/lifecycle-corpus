---
title: "Documentation | Available connectors > ADP"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/adp/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# ADP

<!-- BEGIN GENERATED:intro -->

The ADP connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for ADP.

To create a new ADP source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for ADP-specific configuration and networking. For the complete property reference, see the [official ADP driver documentation ↗](https://cdn.cdata.com/help/JDM/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| [OAuth 2.0 authentication](#oauth-20-authentication) | 🟢 Generally available |
| [Table exports](#table-exports) | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`SSLClientCert` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_SSLClientCert.htm) | Mandatory | Specifies the TLS (SSL) client certificate issued by ADP that your application presents for authentication. | — |
| [`TestConnectionEndpoint` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_TestConnectionEndpoint.htm) | Mandatory | Specifies the API endpoint that the provider uses to test the connection to ADP. | `workers` |
| [`UseUAT` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_UseUAT.htm) | Mandatory | Specifies whether the provider connects to the ADP User Acceptance Testing (UAT) environment instead of production. | `FALSE` |
| [`IncludeCustomFields` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_IncludeCustomFields.htm) | Recommended | A boolean indicating if you would like to include custom fields in the column listing. | `TRUE` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_OAuthClientId.htm) | Recommended | Specifies the client ID (also known as the consumer key) assigned to your custom OAuth application. This ID is required to identify the application to the OAuth authorization server during authentication. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret assigned to your custom OAuth application. This confidential value is used to authenticate the application to the OAuth authorization server. (Custom OAuth applications only.) | — |
| [`SSLClientCertPassword` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_SSLClientCertPassword.htm) | Recommended | Specifies the password required to access the TLS/SSL client certificate store. Use this property if the selected certificate store type requires a password for access. | — |
| [`SSLClientCertType` ↗](https://cdn.cdata.com/help/JDM/jdbc/RSBADP_p_SSLClientCertType.htm) | Recommended | The type of key store containing the TLS/SSL client certificate. | `PFXBLOB` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.adp.com | If `UseUAT=FALSE` |
| accounts.adp.com | If `UseUAT=FALSE` |
| uat-api.adp.com | If `UseUAT=TRUE` |
| uat-accounts.adp.com | If `UseUAT=TRUE` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
