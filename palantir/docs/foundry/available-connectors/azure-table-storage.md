---
title: "Documentation | Available connectors > Azure Table Storage"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/azure-table-storage/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Azure Table Storage

<!-- BEGIN GENERATED:intro -->

The Azure Table Storage connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Azure Table Storage.

To create a new Azure Table Storage source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Azure Table Storage-specific configuration and networking. For the complete property reference, see the [official Azure Table Storage driver documentation ↗](https://cdn.cdata.com/help/CAK/jdbc/pg_connectionj.htm).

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
| [`Account` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_Account.htm) | Mandatory | The Windows Azure Storage account name. | — |
| [`UseSSL` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_UseSSL.htm) | Mandatory | This field sets whether SSL is enabled. The default is true. | `TRUE` |
| [`AccessKey` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_AccessKey.htm) | Recommended | The key for the storage account. | — |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_AuthScheme.htm) | Recommended | The scheme used for authentication. Accepted entries are AccessKey, SharedAccessSignature, AzureAD, AzureServicePrincipal, AzureServicePrincipalCert and AzureMSI. The default value is SharedAccessSignature. | `AccessKey` |
| [`Backend` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_Backend.htm) | Recommended | The backend where data is stored. | `Storage` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Tables` ↗](https://cdn.cdata.com/help/CAK/jdbc/RSBAzure_p_Tables.htm) | Recommended | This property restricts the tables reported to a subset of the available tables. For example, Tables=TableA,TableB,TableC. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Account>.table.core.windows.net | If `Backend=Storage` (default) |
| \<Account>.table.cosmosdb.azure.com | If `Backend=CosmosDB` |
| \<Account> | If `Backend=AzureStack` or Emulator, specify the full URL in Account |
| login.microsoftonline.com | If `AuthScheme=AzureAD` AND `AzureEnvironment=GLOBAL` (default) |
| login.chinacloudapi.cn | If `AuthScheme=AzureAD` AND `AzureEnvironment=CHINA` |
| login.microsoftonline.us | If `AuthScheme=AzureAD` AND `AzureEnvironment=USGOVT` or USGOVTDOD |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
