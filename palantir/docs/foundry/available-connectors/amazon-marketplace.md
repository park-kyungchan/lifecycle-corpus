---
title: "Documentation | Available connectors > Amazon Marketplace"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/amazon-marketplace/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Amazon Marketplace

<!-- BEGIN GENERATED:intro -->

The Amazon Marketplace connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Amazon Marketplace.

To create a new Amazon Marketplace source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Amazon Marketplace-specific configuration and networking. For the complete property reference, see the [official Amazon Marketplace driver documentation ↗](https://cdn.cdata.com/help/ONK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Amazon Marketplace connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`IncludeReports` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_IncludeReports.htm) | Recommended | Set this connection property to true to expose already created reports as views, this property is available for both schemas (SellerCentral and VendorCentral). | `FALSE` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`Marketplace` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_Marketplace.htm) | Recommended | The Marketplace region that you are registered to sell in. | `United States` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_Schema.htm) | Recommended | The type of schema to use. | `Marketplace` |
| [`SellerId` ↗](https://cdn.cdata.com/help/ONK/jdbc/RSBAmazonMarketplace_p_SellerId.htm) | Recommended | The Seller ID or merchant identifier you received when creating the account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| sts.\<AWSRegion>.amazon.com | If `Schema=SellingPartner,`  AWSRegion Mappings |
| sellingpartnerapi-\<AWSRegion>.amazon.com | If `Schema=SellingPartner,` SellingPartner Mappings |
| sandbox.sellingpartnerapi-\<AWSRegion>.amazon.com | If `Schema=SellingPartner` and `UseSandbox=True,` SellingPartner Sandbox Mappings |
| mws.amazonservices.\<Marketplace> | If `Schema=Marketplace,` AWSMarketplace Mappings |
| api.amazon.com | If using OAuth |
| Seller Central URLs | If using OAuth |
| oa.cdata.com | If using the embedded CData OAuth credentials |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

## Extracting files

Files can be extracted from Amazon Marketplace by executing the [GetReport ↗](https://cdn.cdata.com/help/ONK/jdbc/pg_SellerCentralsp-getreport.htm) stored procedure.

To extract a file, add the following SQL query in the sync definition.

```sql
EXECUTE GetReport @ReportDocumentId = '1234'
```

This will produce an output dataset with the file content stored in a Base64 encoded string column, which should be decoded to binary in a downstream data transformation.
