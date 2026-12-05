---
title: "Documentation | SAP applications > SAP HANA XSA"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/sap-hana-xsa/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SAP HANA XSA

<!-- BEGIN GENERATED:intro -->

The SAP HANA XSA connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for SAP HANA XSA.

To create a new SAP HANA XSA source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for SAP HANA XSA-specific configuration and networking. For the complete property reference, see the [official SAP HANA XSA driver documentation ↗](https://cdn.cdata.com/help/HHK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The SAP HANA XSA connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`URL` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_URL.htm) | Mandatory | The OData service endpoint. | `https://{host}:{port}/{odataService}` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to SAP HANA XSA. | `OAuthPassword` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OAuthGrantType` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_OAuthGrantType.htm) | Recommended | Specifies the grant type for the chosen OAuth flow. This value should be the same as the grant\_type that was set during OAuth custom application creation. | `PASSWORD` |
| [`Password` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`User` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_User.htm) | Recommended | Specifies the user ID of the authenticating SAP HANA XSA user account. | — |
| [`XSUAAURL` ↗](https://cdn.cdata.com/help/HHK/jdbc/RSBSAPHanaXSA_p_XSUAAURL.htm) | Recommended | The URL to retrieve the OAuth access token from. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. OData Service Endpoint - URL connection property (i.e., `URL='http://hxehost.com/euro.xsodata'`) |
| \<XSUAAURL> | If `AuthScheme=OAuth,OAuthPassword` - URL to retrieve Access Token from |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
