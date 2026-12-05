---
title: "Documentation | Available connectors > Zuora"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/zuora/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Zuora

<!-- BEGIN GENERATED:intro -->

The Zuora connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Zuora.

To create a new Zuora source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Zuora-specific configuration and networking. For the complete property reference, see the [official Zuora driver documentation ↗](https://cdn.cdata.com/help/HZK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Zuora connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/HZK/jdbc/RSBZuora_p_OAuthClientId.htm) | Mandatory | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/HZK/jdbc/RSBZuora_p_OAuthClientSecret.htm) | Mandatory | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/HZK/jdbc/RSBZuora_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`Tenant` ↗](https://cdn.cdata.com/help/HZK/jdbc/RSBZuora_p_Tenant.htm) | Recommended | The Tenant type of your hosted application. | `USProduction` |
| [`ZuoraService` ↗](https://cdn.cdata.com/help/HZK/jdbc/RSBZuora_p_ZuoraService.htm) | Recommended | Specifies which execution service or schema to use. You can find more details in the Establishing a Connection section. | `AQuADataExport` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| rest.zuora.com | If `Tenant=USProduction` (default) |
| rest.apisandbox.zuora.com | If `Tenant=USAPISandbox` |
| rest.pt1.zuora.com | If `Tenant=USPerformanceTest` |
| rest.eu.zuora.com | If `Tenant=EUProduction` |
| rest.sandbox.eu.zuora.com | If `Tenant=EUSandbox` |
| rest.na.zuora.com | If `Tenant=USCloudProduction` |
| rest.sandbox.na.zuora.com | If `Tenant=USCloudAPISandbox` |
| rest.test.zuora.com | If `Tenant=USCentralSandbox` |
| rest.test.eu.zuora.com | If `Tenant=EUCentralSandbox` |
| \<URL> | URL connection property for US Production copy environment |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
