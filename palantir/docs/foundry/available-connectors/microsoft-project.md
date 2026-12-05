---
title: "Documentation | Available connectors > Microsoft Project"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-project/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Project

<!-- BEGIN GENERATED:intro -->

The Microsoft Project connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Project.

To create a new Microsoft Project source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Project-specific configuration and networking. For the complete property reference, see the [official Microsoft Project driver documentation ↗](https://cdn.cdata.com/help/COK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| [OAuth 2.0 authentication](#oauth-20-authentication) | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`URL` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_URL.htm) | Mandatory | URL to the MS Project Web App. For example, https://MyOrganization.sharepoint.com/sites/pwa/. | `https://contoso.com/sites/pwa/` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_AuthScheme.htm) | Recommended | The scheme used for authentication. Accepted entries are SharePointOnlineCookies,OAuth,OKTA,ADFS,AzureAD and OneLogin. | `SharePointOnlineCookies` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Password` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_Schema.htm) | Recommended | The type of schema to use: ODataV1 or ODataV2. | `ODataV2` |
| [`User` ↗](https://cdn.cdata.com/help/COK/jdbc/RSBMSProject_p_User.htm) | Recommended | Specifies the user ID of the authenticating Microsoft Project user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always |
| \<SSOLoginURL> | If `AuthScheme=ADFS,` OKTA |
| login.microsoftonline.com | If `AuthScheme=AzureAD,` OAuth AND `AzureEnvironment=GLOBAL` (default) |
| login.chinacloudapi.cn | If `AuthScheme=AzureAD,` OAuth AND `AzureEnvironment=CHINA` |
| login.microsoftonline.us | If `AuthScheme=AzureAD,` OAuth AND `AzureEnvironment=USGOVT` or USGOVTDOD |
| \<Subdomain>.onelogin.com | If `AuthScheme=OneLogin,` set in SSOProperties |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
