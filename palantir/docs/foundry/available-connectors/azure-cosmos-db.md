---
title: "Documentation | Available connectors > Azure Cosmos DB"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/azure-cosmos-db/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Azure Cosmos DB

<!-- BEGIN GENERATED:intro -->

The Azure Cosmos DB connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Azure Cosmos DB.

To create a new Azure Cosmos DB source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Azure Cosmos DB-specific configuration and networking. For the complete property reference, see the [official Azure Cosmos DB driver documentation ↗](https://cdn.cdata.com/help/EHK/jdbc/pg_connectionj.htm).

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
| [`AccountEndpoint` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_AccountEndpoint.htm) | Mandatory | The value should be the Cosmos DB account URL from the Keys blade of the Cosmos DB account. | `https://<URL>` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_AuthScheme.htm) | Mandatory | The type of authentication to use when connecting to Azure Cosmos DB. | `AccountKey` |
| [`AccountKey` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_AccountKey.htm) | Recommended | A master key token or a resource token for connecting to the Azure Cosmos DB REST API. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/EHK/jdbc/RSBCosmosdb_p_Schema.htm) | Recommended | Specify the Azure Cosmos DB database you want to work with. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<AccountEndpoint> | Always. AccountEndpoint connection property (may be in the format https://\<Server>:\<Port> or may be a full URL) |
| login.microsoftonline.com | If `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=GLOBAL` (default) |
| login.chinacloudapi.cn | If `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=CHINA` |
| login.microsoftonline.us | If `AuthScheme=AzureAD,` AzureServicePrincipal, AzureServicePrincipalCert AND `AzureEnvironment=USGOVT` or USGOVTDOD |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
