---
title: "Documentation | Available connectors > SAS Xpt"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/sas-xpt/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SAS Xpt

<!-- BEGIN GENERATED:intro -->

The SAS Xpt connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for SAS Xpt.

To create a new SAS Xpt source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for SAS Xpt-specific configuration and networking. For the complete property reference, see the [official SAS Xpt driver documentation ↗](https://cdn.cdata.com/help/JXK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The SAS Xpt connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`ConnectionType` ↗](https://cdn.cdata.com/help/JXK/jdbc/RSBSASXpt_p_ConnectionType.htm) | Mandatory | Specifies the file storage service, server, or file access protocol through which your SAS Xpt files are stored and retrieved. | `Local` |
| [`URI` ↗](https://cdn.cdata.com/help/JXK/jdbc/RSBSASXpt_p_URI.htm) | Mandatory | The Uniform Resource Identifier (URI) for the SASXpt resource location. | `C:\folder` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/JXK/jdbc/RSBSASXpt_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/JXK/jdbc/RSBSASXpt_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/JXK/jdbc/RSBSASXpt_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
