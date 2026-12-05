---
title: "Documentation | Available connectors > Basecamp"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/basecamp/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Basecamp

<!-- BEGIN GENERATED:intro -->

The Basecamp connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Basecamp.

To create a new Basecamp source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Basecamp-specific configuration and networking. For the complete property reference, see the [official Basecamp driver documentation ↗](https://cdn.cdata.com/help/BCK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Basecamp connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`AccountId` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_AccountId.htm) | Mandatory | Account Id of the currently authenticated user. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_Schema.htm) | Mandatory | Specify the Basecamp version to connect with. | `V2` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Password` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_Password.htm) | Recommended | Password of the currently authenticated user. | — |
| [`ProjectId` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_ProjectId.htm) | Recommended | The Project Id of the currently authenticated user. | — |
| [`User` ↗](https://cdn.cdata.com/help/BCK/jdbc/RSBBasecamp_p_User.htm) | Recommended | Username of the currently authenticated user. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| launchpad.37signals.com | Required for OAuth flows - not used for basic auth |
| 3.basecampapi.com | Required if connecting to basecamp V3 instance |
| basecamp.com | Required if connecting to basecamp V1/V2 instance |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
