---
title: "Documentation | Available connectors > Salesforce Marketing Cloud Account Engagement"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/salesforce-marketing-cloud-account-engagement/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Salesforce Marketing Cloud Account Engagement

<!-- BEGIN GENERATED:intro -->

The Salesforce Marketing Cloud Account Engagement connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Salesforce Marketing Cloud Account Engagement.

To create a new Salesforce Marketing Cloud Account Engagement source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Salesforce Marketing Cloud Account Engagement-specific configuration and networking. For the complete property reference, see the [official Salesforce Marketing Cloud Account Engagement driver documentation ↗](https://cdn.cdata.com/help/GPK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Salesforce Marketing Cloud Account Engagement connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |
| [OAuth 2.0 authentication](#oauth-20-authentication) | 🟡 Beta |
| [Table exports](#table-exports) | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`BusinessUnitID` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_BusinessUnitID.htm) | Mandatory | Your Salesforce Marketing Cloud Account Engagement Business Unit ID (BU). Required when connecting via OAuth 2.0. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_Schema.htm) | Mandatory | Specify the Salesforce Marketing Cloud Account Engagement API version to use. SalesforcePardotV5 is the rebuilt API. | `SalesforcePardotV5` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to Salesforce Marketing Cloud Account Engagement. | `OAuthPassword` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`IsDemoAccount` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_IsDemoAccount.htm) | Recommended | Whether the provided account is a demo account or not. | `FALSE` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Password` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_Password.htm) | Recommended | The password of the user that is SSO-enabled. | — |
| [`User` ↗](https://cdn.cdata.com/help/GPK/jdbc/RSBSalesforcePardot_p_User.htm) | Recommended | The user that is SSO-enabled. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| pi.pardot.com | If `IsDemoAccount=FALSE` (default) |
| pi.demo.pardot.com | If `IsDemoAccount=TRUE` |
| login.salesforce.com | If `UseSalesforceSandbox=FALSE` (default) |
| \<Site>.my.salesforce.com | Always. URL returned by API after authentication |
| test.salesforce.com | If `UseSalesforceSandbox=TRUE` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
