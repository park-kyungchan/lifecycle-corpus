---
title: "Documentation | Available connectors > Microsoft SharePoint Excel"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-sharepoint-excel/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft SharePoint Excel

<!-- BEGIN GENERATED:intro -->

The Microsoft SharePoint Excel connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft SharePoint Excel.

To create a new Microsoft SharePoint Excel source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft SharePoint Excel-specific configuration and networking. For the complete property reference, see the [official Microsoft SharePoint Excel driver documentation ↗](https://cdn.cdata.com/help/DTK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Microsoft SharePoint Excel connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |

<!-- END GENERATED:capabilities -->

Use this connector to read workbook data through Excel Services on an on-premises SharePoint server, then ingest it with a batch sync. The server must expose the Excel Services API; storing an Excel file in SharePoint is not sufficient. The driver lists [SharePoint 2010 and 2013 ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_SharePointVersion.htm) in its `SharePointVersion` property.

## Choose an Excel connector

| How you access workbook data | Connector or workflow |
|---|---|
| Excel Services API on an on-premises SharePoint server | Microsoft SharePoint Excel, described on this page |
| Microsoft 365 workbook access in SharePoint Online or OneDrive | [Microsoft Excel Online](/docs/foundry/available-connectors/microsoft-excel-online/) |
| Workbook files in a supported storage backend | [Microsoft Excel](/docs/foundry/available-connectors/microsoft-excel/) |
| Excel files already ingested into Foundry | [Parse the files in Foundry](/docs/foundry/microsoft-excel/transforms-excel-parser/) |

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`AuthScheme` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_AuthScheme.htm) | Mandatory | The scheme used for authentication. Accepted entries are NTLM,Basic,Digest,Forms,None,Negotiate,ADFS. | `NTLM` |
| [`File` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_File.htm) | Mandatory | The name of the Excel file to which to connect. | `Book1.xlsx` |
| [`SharePointVersion` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_SharePointVersion.htm) | Mandatory | The version of the SharePoint server to which you are connecting. | `SharePoint 2013` |
| [`URL` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_URL.htm) | Mandatory | The base URL for a site or site collection. | `https://myorg.sharepoint.com` |
| [`Folder` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_Folder.htm) | Recommended | The folder containing the workbook specified by the File property. | — |
| [`Library` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_Library.htm) | Recommended | The Document Library to which to connect. | — |
| [`Password` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_Password.htm) | Recommended | The password of the account used to authenticate to the server. | — |
| [`User` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_User.htm) | Recommended | The username of the account used to authenticate to the server. | — |
| [`UseRESTAPI` ↗](https://cdn.cdata.com/help/DTK/jdbc/RSBExcelServices_p_UseRESTAPI.htm) | Recommended | Whether or not the REST API is used for retrieving data. | `TRUE` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property |
| \<KerberosKDC>:88 | If `AuthScheme=Negotiate` |
| \<KerberosServiceKDC>:88 | If `AuthScheme=Negotiate` AND Kerberos topology uses multiple realms |
| \<SSOLoginURL> | If `AuthScheme=ADFS` |

<!-- END GENERATED:networking -->
