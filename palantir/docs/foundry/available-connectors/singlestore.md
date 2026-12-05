---
title: "Documentation | Available connectors > SingleStore"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/singlestore/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SingleStore

<!-- BEGIN GENERATED:intro -->

The SingleStore connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for SingleStore.

To create a new SingleStore source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for SingleStore-specific configuration and networking. For the complete property reference, see the [official SingleStore driver documentation ↗](https://cdn.cdata.com/help/JMK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The SingleStore connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_AuthScheme.htm) | Mandatory | The scheme used for authentication. | `Password` |
| [`Server` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_Server.htm) | Mandatory | The host name or IP of the server hosting the SingleStore database. | `{serverAddress}` |
| [`UseSSL` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_UseSSL.htm) | Mandatory | This field sets whether SSL is enabled. | `TRUE` |
| [`Database` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_Database.htm) | Recommended | The name of the SingleStore database. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`Password` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`Port` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_Port.htm) | Recommended | The port of the server hosting the SingleStore database. | `3306` |
| [`User` ↗](https://cdn.cdata.com/help/JMK/jdbc/RSBSinglestore_p_User.htm) | Recommended | Specifies the user ID of the authenticating SingleStore user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<Server>:\<Port> | If `UseSSH=FALSE,` Server supports listing multiple addresses (i.e., `Server='192.168.1.100,192.168.1.101'`). Port supports listing multiple addresses (i.e., `Port='3306, 3307'`); default `Port=3306` |
| \<SSHServer>:\<SSHPort> | If `UseSSH=TRUE,` default `SSHPort=22` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
