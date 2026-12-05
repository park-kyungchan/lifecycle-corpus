---
title: "Documentation | Available connectors > MYOB"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/myob/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# MYOB

<!-- BEGIN GENERATED:intro -->

The MYOB connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for MYOB.

To create a new MYOB source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for MYOB-specific configuration and networking. For the complete property reference, see the [official MYOB driver documentation ↗](https://cdn.cdata.com/help/UMK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The MYOB connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`Instance` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_Instance.htm) | Mandatory | Whether to use On-Premise instance or Cloud instance when connecting to MyOB. | `Cloud` |
| [`CompanyFileId` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_CompanyFileId.htm) | Recommended | The ID of the company file. If not specified, the ID of the first returned company file will be used. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Password` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`URL` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_URL.htm) | Recommended | The URL of the MYOB instance. | `https://myMYOBInstance/accountright` |
| [`User` ↗](https://cdn.cdata.com/help/UMK/jdbc/RSBMYOB_p_User.htm) | Recommended | Specifies the user ID of the authenticating MYOB user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.myob.com | If `Instance=Cloud` (default) |
| secure.myob.com | If `Instance=Cloud` (default) |
| \<URL> | URL field for on-premise |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
