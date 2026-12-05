---
title: "Documentation | Available connectors > Pipedrive"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/pipedrive/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Pipedrive

<!-- BEGIN GENERATED:intro -->

The Pipedrive connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Pipedrive.

To create a new Pipedrive source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Pipedrive-specific configuration and networking. For the complete property reference, see the [official Pipedrive driver documentation ↗](https://cdn.cdata.com/help/KDK/jdbc/pg_connectionj.htm).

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
| [`CompanyDomain` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_CompanyDomain.htm) | Mandatory | The company domain used for accessing your Pipedrive account. | `https://myCompanyDomain.pipedrive.com` |
| [`Schema` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_Schema.htm) | Mandatory | Specify the Pipedrive API version to use. | `V1` |
| [`APIToken` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_APIToken.htm) | Recommended | The API Token used for accessing your PipeDrive account. | — |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_AuthScheme.htm) | Recommended | Whether to use Basic Authentication or OAuth Authentication when connecting to PipeDrive. | `Basic` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/KDK/jdbc/RSBPipeDrive_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<CompanyDomain> | Always. CompanyDomain connection property |
| oauth.pipedrive.com | If `AuthScheme=OAuth` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
