---
title: "Documentation | Available connectors > Trello"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/trello/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Trello

<!-- BEGIN GENERATED:intro -->

The Trello connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Trello.

To create a new Trello source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Trello-specific configuration and networking. For the complete property reference, see the [official Trello driver documentation ↗](https://cdn.cdata.com/help/UTK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Trello connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_AuthScheme.htm) | Mandatory | The scheme used for authentication. Accepted entries are Token and OAuth. | `OAuth` |
| [`APIKey` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_APIKey.htm) | Recommended | The Trello API key. | — |
| [`BoardId` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_BoardId.htm) | Recommended | The Trello BoardId. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Token` ↗](https://cdn.cdata.com/help/UTK/jdbc/RSBTrello_p_Token.htm) | Recommended | The Trello Token. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.trello.com | Always |
| trello.com | If `AuthScheme=OAuth` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
