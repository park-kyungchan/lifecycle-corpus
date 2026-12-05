---
title: "Documentation | Available connectors > IBM Cloud Object Storage"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/ibm-cloud-object-storage/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# IBM Cloud Object Storage

<!-- BEGIN GENERATED:intro -->

The IBM Cloud Object Storage connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for IBM Cloud Object Storage.

To create a new IBM Cloud Object Storage source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for IBM Cloud Object Storage-specific configuration and networking. For the complete property reference, see the [official IBM Cloud Object Storage driver documentation ↗](https://cdn.cdata.com/help/GMK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The IBM Cloud Object Storage connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`ApiKey` ↗](https://cdn.cdata.com/help/GMK/jdbc/RSBIBMCloudObjectStorage_p_ApiKey.htm) | Mandatory | The API Key used to identify the user to IBM Cloud. | — |
| [`CloudObjectStorageCRN` ↗](https://cdn.cdata.com/help/GMK/jdbc/RSBIBMCloudObjectStorage_p_CloudObjectStorageCRN.htm) | Recommended | The CRN which uniquely identifies your Cloud Object Storage instance in IBM Cloud. | — |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/GMK/jdbc/RSBIBMCloudObjectStorage_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `GETANDREFRESH` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| iam.bluemix.net | Always |
| resource-controller.cloud.ibm.com | Always |
| \<Region>.cloud-object-storage.appdomain.cloud | Always. Region connection property is mapped (may also be returned by IBM or part of CRN) |

<!-- END GENERATED:networking -->

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->
