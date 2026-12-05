---
title: "Documentation | Available connectors > Azure Active Directory"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/azure-active-directory/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Azure Active Directory

<!-- BEGIN GENERATED:intro -->

The Azure Active Directory connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Azure Active Directory.

To create a new Azure Active Directory source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Azure Active Directory-specific configuration and networking. For the complete property reference, see the [official Azure Active Directory driver documentation ↗](https://cdn.cdata.com/help/CJM/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| [Table exports](#table-exports) | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`DefaultGroups` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_DefaultGroups.htm) | Mandatory | Determines whether to use the /me/memberOf or /groups endpoint for user authentication. | `AllGroups` |
| [`DefaultUser` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_DefaultUser.htm) | Mandatory | Determines whether to use the /me or /users endpoint for user authentication. | `AllUsers` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_AuthScheme.htm) | Recommended | Specifies the type of authentication to use when connecting to Azure Active Directory. If this property is left blank, the default authentication is used. | `AzureServicePrincipal` |
| [`AzureTenant` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_AzureTenant.htm) | Recommended | Identifies the Azure Active Directory tenant being used to access data. Accepts either the tenant's domain name (for example, contoso.onmicrosoft.com ) or its directory (tenant) ID. | — |
| [`GroupId` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_GroupId.htm) | Recommended | Specify a default GroupId. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_OAuthClientId.htm) | Recommended | Specifies the client ID (also known as the consumer key) assigned to your custom OAuth application. This ID is required to identify the application to the OAuth authorization server during authentication. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret assigned to your custom OAuth application. This confidential value is used to authenticate the application to the OAuth authorization server. (Custom OAuth applications only.) | — |
| [`UserId` ↗](https://cdn.cdata.com/help/CJM/jdbc/RSBAzureActiveDirectory_p_UserId.htm) | Recommended | Specify a default UserId. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | Always. Server and Port connection properties |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
