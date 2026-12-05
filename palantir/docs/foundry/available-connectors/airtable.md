---
title: "Documentation | Available connectors > Airtable"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/airtable/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Airtable

<!-- BEGIN GENERATED:intro -->

The Airtable connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Airtable.

To create a new Airtable source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Airtable-specific configuration and networking. For the complete property reference, see the [official Airtable driver documentation ↗](https://cdn.cdata.com/help/JAK/jdbc/pg_connectionj.htm).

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
| [`DisplayValue` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_DisplayValue.htm) | Mandatory | Specifies the value format. | `FormattedValue` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to Airtable. | `PersonalAccessToken` |
| [`BaseId` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_BaseId.htm) | Recommended | Id of the base. This property is not required when the Metadata API is enabled, but specifying it restricts the metadata that will be retrieved. | — |
| [`BaseName` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_BaseName.htm) | Recommended | The schema to use - which corresponds to the name of the Base in Airtable. This property is only used when the Metadata API is enabled. | — |
| [`DisplayObjectIds` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_DisplayObjectIds.htm) | Recommended | Boolean determining if schema, table, view and column names should be replaced by their corresponding internal ID. | `FALSE` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthAccessToken` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_OAuthAccessToken.htm) | Recommended | A token received after authentication to the OAuth network, granting the user access. The access token is used in place of the user's login ID and password, which stay on the server. | — |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`UseSimpleNames` ↗](https://cdn.cdata.com/help/JAK/jdbc/RSBAirtable_p_UseSimpleNames.htm) | Recommended | Boolean determining if simple names should be used for tables and columns. | `FALSE` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| api.airtable.com | Always |
| airtable.com | If `AuthScheme=OAuthPKCE` |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
