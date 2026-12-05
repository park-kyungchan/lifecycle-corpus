---
title: "Documentation | Available connectors > DocuSign"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/docusign/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# DocuSign

<!-- BEGIN GENERATED:intro -->

The DocuSign connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for DocuSign.

To create a new DocuSign source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for DocuSign-specific configuration and networking. For the complete property reference, see the [official DocuSign driver documentation ↗](https://cdn.cdata.com/help/UCK/jdbc/pg_connectionj.htm).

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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to DocuSign. | `OAuthJWT` |
| [`CallbackURL` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_CallbackURL.htm) | Recommended | The URL users return to after authenticating to DocuSign via OAuth. | `http://localhost:33333` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OAuthJWTCert` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_OAuthJWTCert.htm) | Recommended | The JWT Certificate store. | — |
| [`OAuthJWTCertType` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_OAuthJWTCertType.htm) | Recommended | The type of key store containing the JWT Certificate. | `PEMKEY_BLOB` |
| [`OAuthJWTIssuer` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_OAuthJWTIssuer.htm) | Recommended | The issuer of the Java Web Token. | — |
| [`OAuthJWTSubject` ↗](https://cdn.cdata.com/help/UCK/jdbc/RSBDocuSign_p_OAuthJWTSubject.htm) | Recommended | The user subject for which the application is requesting delegated access. | `<YourUserID>` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| account.docusign.com | If `UseSandbox=FALSE` (default) |
| account-d.docusign.com | Always |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
