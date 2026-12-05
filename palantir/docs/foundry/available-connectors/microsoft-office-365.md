---
title: "Documentation | Available connectors > Microsoft Office 365"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-office-365/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Office 365

<!-- BEGIN GENERATED:intro -->

The Microsoft Office 365 connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Office 365.

To create a new Microsoft Office 365 source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Office 365-specific configuration and networking. For the complete property reference, see the [official Microsoft Office 365 driver documentation ↗](https://cdn.cdata.com/help/CXM/jdbc/pg_connectionj.htm).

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
| [`DefaultGroups` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_DefaultGroups.htm) | Mandatory | Determines the default group context when accessing group-scoped resources in Microsoft Office 365. | `CurrentUser` |
| [`DefaultUser` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_DefaultUser.htm) | Mandatory | Determines the default user context when accessing user-scoped resources in Microsoft Office 365. | `CurrentUser` |
| [`MessageContentType` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_MessageContentType.htm) | Mandatory | Determines whether to return messages in HTML format or as text. | `html` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_AuthScheme.htm) | Recommended | Specifies the type of authentication to use when connecting to Microsoft Office 365. If this property is left blank, the default authentication is used. | `AzureServicePrincipal` |
| [`AzureTenant` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_AzureTenant.htm) | Recommended | Identifies the Microsoft Office 365 tenant being used to access data. Accepts either the tenant's domain name (for example, contoso.onmicrosoft.com ) or its directory (tenant) ID. | — |
| [`GroupId` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_GroupId.htm) | Recommended | Specifies the Id of a Microsoft Office 365 group whose data you want to access. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_OAuthClientId.htm) | Recommended | Specifies the client ID (also known as the consumer key) assigned to your custom OAuth application. This ID is required to identify the application to the OAuth authorization server during authentication. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret assigned to your custom OAuth application. This confidential value is used to authenticate the application to the OAuth authorization server. (Custom OAuth applications only.) | — |
| [`UserId` ↗](https://cdn.cdata.com/help/CXM/jdbc/RSBOffice365_p_UserId.htm) | Recommended | Specifies the Id of a Microsoft Office 365 user whose data you want to access. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| graph.microsoft.com | If `AzureEnvironment=GLOBAL` (default) |
| login.microsoftonline.com | If `AuthScheme=AzureAD` (default), AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=GLOBAL` |
| microsoftgraph.chinacloudapi.cn | If `AzureEnvironment=CHINA` |
| login.chinacloudapi.cn | If `AuthScheme=AzureAD` (default), AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=CHINA` |
| graph.microsoft.us | If `AzureEnvironment=USGOVT` |
| login.microsoftonline.us | If `AuthScheme=AzureAD` (default), AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=USGOVT` or USGOVTDOD |
| dod-graph.microsoft.us | If `AzureEnvironment=USGOVTDOD` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
