---
title: "Documentation | Available connectors > Microsoft Dynamics CRM"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-dynamics-crm/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Dynamics CRM

<!-- BEGIN GENERATED:intro -->

The Microsoft Dynamics CRM connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Dynamics CRM.

To create a new Microsoft Dynamics CRM source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Dynamics CRM-specific configuration and networking. For the complete property reference, see the [official Microsoft Dynamics CRM driver documentation ↗](https://cdn.cdata.com/help/RMK/jdbc/pg_connectionj.htm).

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
| [`CRMVersion` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_CRMVersion.htm) | Mandatory | The type of Dynamics CRM server to which you are connecting. Accepted entries are CRM2011+, CRMOnline. | `CRM2011+` |
| [`URL` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_URL.htm) | Mandatory | The root URL of the organization. For example, a CRM 4.0 or CRM 2011 URL will resemble http://MySite/MyOrganization. For CRM Online, the URL will resemble https://myOrg.crm.dynamics.com/. | `https://myOrg.crm.dynamics.com/, http://mySite/myOrganization` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_AuthScheme.htm) | Recommended | The authentication scheme used. Accepted entries are OAuth,NTLM,Kerberos,AzureServicePrincipal,AzureServicePrincipalCert. | `Auto` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`InternetFacingDeployment` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_InternetFacingDeployment.htm) | Recommended | Whether you are connecting to an Internet Facing Deployment (IFD) for CRM. | `FALSE` |
| [`LanguageCode` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_LanguageCode.htm) | Recommended | The code indicating the language. | `1033` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OrganizationName` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_OrganizationName.htm) | Recommended | The name of the organization. In Dynamics CRM 4.0 without IFD, the organization is specified in the URL; for example, http://website/organizationname. In Dynamics CRM 4.0 with IFD, this property must be set. In other versions of CRM, this property is optional. | — |
| [`Password` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_Password.htm) | Recommended | The password used to authenticate the user. | — |
| [`ServerVersion` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_ServerVersion.htm) | Recommended | The Server SDK version of DynamicsCRM. | — |
| [`User` ↗](https://cdn.cdata.com/help/RMK/jdbc/RSBDynamicsCRM_p_User.htm) | Recommended | The SharePoint user account used to authenticate. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property |
| \<ADFSServer> | If `CRMVersion='CRM2011+'` (Default) and `AuthScheme=AzureAD` |
| login.microsoftonline.com | If `CRMVersion=CRMOnline` AND `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=GLOBAL` (default) |
| login.chinacloudapi.cn | If `CRMVersion=CRMOnline` AND `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=CHINA` |
| login.microsoftonline.us | If `CRMVersion=CRMOnline` AND `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=USGOVT` or USGOVTDOD |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
