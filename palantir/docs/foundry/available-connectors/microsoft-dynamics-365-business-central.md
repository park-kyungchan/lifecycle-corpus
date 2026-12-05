---
title: "Documentation | Available connectors > Microsoft Dynamics 365 Business Central"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-dynamics-365-business-central/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Dynamics 365 Business Central

<!-- BEGIN GENERATED:intro -->

The Microsoft Dynamics 365 Business Central connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Dynamics 365 Business Central.

To create a new Microsoft Dynamics 365 Business Central source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Dynamics 365 Business Central-specific configuration and networking. For the complete property reference, see the [official Microsoft Dynamics 365 Business Central driver documentation ↗](https://cdn.cdata.com/help/FBK/jdbc/pg_connectionj.htm).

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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/FBK/jdbc/RSBDynamics365_p_AuthScheme.htm) | Mandatory | Whether to use OAuth Authentication or Access Key Authentication when connecting to Business Central. | `AzureAD` |
| [`OrganizationURL` ↗](https://cdn.cdata.com/help/FBK/jdbc/RSBDynamics365_p_OrganizationURL.htm) | Mandatory | The URL to your Dynamics 365 organization, sometimes referred to as the resource. | `https://businesscentral.dynamics.com/<Organization>/` |
| [`Company` ↗](https://cdn.cdata.com/help/FBK/jdbc/RSBDynamics365_p_Company.htm) | Recommended | The name of the Microsoft Dynamics 365 Business Central company. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/FBK/jdbc/RSBDynamics365_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/FBK/jdbc/RSBDynamics365_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/FBK/jdbc/RSBDynamics365_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<OrganizationURL> | Always. OrganizationURL connection property (will contain more than just the base domain) |
| api.businesscentral.dynamics.com | This endpoint will likely be used in any cloud instance, unless on-prem is used |
| login.microsoftonline.com | If `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=GLOBAL` (default) |
| login.chinacloudapi.cn | If `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=CHINA` |
| login.microsoftonline.us | If `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=USGOVT` or USGOVTDOD |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
