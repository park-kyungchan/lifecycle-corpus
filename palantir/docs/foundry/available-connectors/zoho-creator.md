---
title: "Documentation | Available connectors > Zoho Creator"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/zoho-creator/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Zoho Creator

<!-- BEGIN GENERATED:intro -->

The Zoho Creator connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Zoho Creator.

To create a new Zoho Creator source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Zoho Creator-specific configuration and networking. For the complete property reference, see the [official Zoho Creator driver documentation ↗](https://cdn.cdata.com/help/KCK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Zoho Creator connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`Region` ↗](https://cdn.cdata.com/help/KCK/jdbc/RSBZohoCreator_p_Region.htm) | Mandatory | The Top Level Domain (TLD) in the server URL. | `US` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/KCK/jdbc/RSBZohoCreator_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/KCK/jdbc/RSBZohoCreator_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/KCK/jdbc/RSBZohoCreator_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`ReportFormRelations` ↗](https://cdn.cdata.com/help/KCK/jdbc/RSBZohoCreator_p_ReportFormRelations.htm) | Recommended | The mapping of the reports and forms in the application. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/KCK/jdbc/RSBZohoCreator_p_Schema.htm) | Recommended | Specify the application name to connect with. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<APIDomain> - default: creatorapp.zoho.\<Region> | Always. Region connection property maps to TLD (default `Region=US` --> .com); APIDomain can be used when manually setting OAuthAccessToken |
| \<AccountsServer> - default: accounts.zoho.\<Region> | Always. Retrieved automatically with OAuth flow; set in AccountsServer connection property when manually providing OAuthAccessToken |

### Region mappings

Use the following region mapping to complete the domain URL:

| Region  | Endpoint |
|--- |--- |
| US | .com |
| Europe | .eu |
| India | .in |
| Australia | .com.au |
| Japan | .jp |
| China | .com.cn |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
