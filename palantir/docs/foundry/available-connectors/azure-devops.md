---
title: "Documentation | Available connectors > Azure DevOps"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/azure-devops/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Azure DevOps

<!-- BEGIN GENERATED:intro -->

The Azure DevOps connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Azure DevOps.

To create a new Azure DevOps source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Azure DevOps-specific configuration and networking. For the complete property reference, see the [official Azure DevOps driver documentation ↗](https://cdn.cdata.com/help/HNK/jdbc/pg_connectionj.htm).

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
| [`AzureDevOpsEdition` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_AzureDevOpsEdition.htm) | Mandatory | The edition of AzureDevOps being used. Set either \[AzureDevOps Online] or \[AzureDevOps OnPremise]. | `AzureDevOps Online` |
| [`Organization` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_Organization.htm) | Mandatory | The name of the Organization or Collection, depending upon the value of AzureDevOpsEdition . | — |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to Azure DevOps. Azure DevOps OnPremise connections support only Basic authentication. | `Basic` |
| [`Catalog` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_Catalog.htm) | Recommended | Specify this property to connect with a particular catalog. | — |
| [`IncludeCustomFields` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_IncludeCustomFields.htm) | Recommended | A boolean indicating if you would like to include custom fields in the column listing. | `TRUE` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`PersonalAccessToken` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_PersonalAccessToken.htm) | Recommended | The personal access token used for accessing the data in your organization. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/HNK/jdbc/RSBAzureDevOps_p_Schema.htm) | Recommended | Specify this property to connect with a particular schema. | `REST` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| dev.azure.com | If `Schema=REST` (default) AND `AzureDevOpsEdition='AzureDevOps Online'` (default) |
| analytics.dev.azure.com | If `Schema=Analytics` AND `AzureDevOpsEdition='AzureDevOps Online'` (default) |
| \<URL> | If `AzureDevOpsEdition='AzureDevOps OnPremise'` |
| login.microsoftonline.com | If `AuthScheme=AzureAD` (default) AND `AzureEnvironment=GLOBAL` (default) |
| login.chinacloudapi.cn | If `AuthScheme=AzureAD` (default) AND `AzureEnvironment=CHINA` |
| login.microsoftonline.us | If `AuthScheme=AzureAD` (default) AND `AzureEnvironment=USGOVT` or USGOVTDOD |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
