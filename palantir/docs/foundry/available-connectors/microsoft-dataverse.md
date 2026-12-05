---
title: "Documentation | Available connectors > Microsoft Dataverse"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-dataverse/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Dataverse

<!-- BEGIN GENERATED:intro -->

The Microsoft Dataverse connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Dataverse.

To create a new Microsoft Dataverse source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Dataverse-specific configuration and networking. For the complete property reference, see the [official Microsoft Dataverse driver documentation ↗](https://cdn.cdata.com/help/UVK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| [Table exports](#table-exports) | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`AuthScheme` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_AuthScheme.htm) | Mandatory | Specifies the type of authentication to use when connecting to Microsoft Dataverse. If this property is left blank, the default authentication is used. | `AzureAD` |
| [`OrganizationURL` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_OrganizationURL.htm) | Mandatory | The URL to your Dynamics 365 organization, sometimes referred to as the resource. To find the correct URL for your Microsoft Dataverse instance, search the Web Services page. | — |
| [`Schema` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_Schema.htm) | Mandatory | Specifies the schema to use when listing metadata from Microsoft Dataverse. | `Entities` |
| [`AzureTenant` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_AzureTenant.htm) | Recommended | Identifies the Microsoft Dataverse tenant being used to access data, either by name (for example, contoso.onmicrosoft.com) or ID. (Conditional). | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`OAuthGrantType` ↗](https://cdn.cdata.com/help/UVK/jdbc/RSBDynamics365_p_OAuthGrantType.htm) | Recommended | Specifies the grant type for the chosen OAuth flow. This value should be the same as the grant\_type that was set during OAuth custom application creation. | `CLIENT` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
