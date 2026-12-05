---
title: "Documentation | Available connectors > Microsoft Excel"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/microsoft-excel/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Microsoft Excel

<!-- BEGIN GENERATED:intro -->

The Microsoft Excel connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Microsoft Excel.

To create a new Microsoft Excel source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Microsoft Excel-specific configuration and networking. For the complete property reference, see the [official Microsoft Excel driver documentation ↗](https://cdn.cdata.com/help/RXK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Microsoft Excel connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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

## Introduction

The Microsoft Excel connector reads workbooks from file storage and exposes their worksheets and cell ranges as relational tables.

:::callout{theme="warning" title="A read can modify the workbook"}
To read stored formula values without updating the workbook, set [`Recalculate` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_Recalculate.htm) to `FALSE`, particularly when other processes also write to the workbook. By default, the connector recalculates formulas affected by changed cells when it reads and writes the results back to the worksheet.
:::

For scheduled reads, use a [batch sync](/docs/foundry/data-connection/set-up-sync/) to write these tables to a dataset. See [Writing data](#writing-data) to update a workbook.

:::callout{theme="neutral"}
For a one-time upload of an Excel file from your computer, [drag it into Foundry](/docs/foundry/compass/manually-upload-data/).
:::

Supported storage systems include Amazon S3, Azure Blob Storage, OneDrive, SharePoint, and SFTP servers. See the [`ConnectionType` reference ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_ConnectionType.htm) for the complete list.

### Choose an Excel connector

Palantir provides three Excel connectors, suited to different storage locations and access methods.

| Connector | Use when |
|---|---|
| Microsoft Excel (this page) | You need to read worksheets and cell ranges as relational tables from a workbook stored in a supported file storage system. |
| [Microsoft Excel Online](/docs/foundry/available-connectors/microsoft-excel-online/) | You need to access a workbook in OneDrive for Business or SharePoint Online through Microsoft Graph, using Microsoft Entra ID authentication. |
| [Microsoft SharePoint Excel](/docs/foundry/available-connectors/microsoft-sharepoint-excel/) | You need to access a workbook on an on-premises SharePoint Server 2010 or 2013 deployment. For SharePoint Online, use Microsoft Excel Online. |

Use the Microsoft Excel connector when your workbooks have a consistent tabular structure and you need worksheets or cell ranges exposed directly as source tables.

For greater flexibility over worksheet selection, cell ranges, data types, and workbook-specific parsing, ingest the workbook as a file with its storage connector. Storage connectors include [Amazon S3](/docs/foundry/available-connectors/amazon-s3/), [Microsoft OneDrive](/docs/foundry/available-connectors/microsoft-onedrive/), [Microsoft SharePoint](/docs/foundry/available-connectors/microsoft-sharepoint/), and [Google Drive](/docs/foundry/available-connectors/google-drive/). Then parse it in a transform using the [Excel parser for Transforms](/docs/foundry/microsoft-excel/transforms-excel-parser/), the [`parseExcel` function](/docs/foundry/pb-functions-transform/parseExcelV2/) in Pipeline Builder, or a library such as `pandas.read_excel` or `openpyxl`.

## Authentication

To authenticate to the storage system that holds your workbook, set `ConnectionType` to the appropriate storage system. Review the CData [`ConnectionType` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_ConnectionType.htm) and [`AuthScheme` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_AuthScheme.htm) documentation for the supported authentication methods and required properties.

For example, to access a workbook in OneDrive using delegated Microsoft Entra ID authentication, set `ConnectionType` to `OneDrive`, `AuthScheme` to `AzureAD`, and `InitiateOAuth` to `REFRESH`. Provide your application's `OAuthClientId` and `OAuthClientSecret`, then follow the [OAuth 2.0 authentication](#oauth-20-authentication) guidance.

## Reading data

To read Excel data into Foundry, select a worksheet table in the source explorer and [set up a batch sync](/docs/foundry/data-connection/set-up-sync/).

Each worksheet is a table under the `CData` catalog, with the workbook as its schema. To discover multiple workbooks, set `URI` to a folder rather than a single file. The connector discovers the workbooks in that folder.

Excel columns can contain values of different types, so columns containing numbers may be read as text. To use those values as numbers, convert the column types in a transform after the sync.

![The Data Connection source explorer shows a Microsoft Excel folder source. The CData catalog is expanded to workbook schemas for Plants and Trees. The Plants worksheet is selected, and its rows appear in the preview pane.](/docs/resources/foundry/available-connectors/excel-source-explorer.png)

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`ConnectionType` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_ConnectionType.htm) | Mandatory | Specifies the file storage service, server, or file access protocol through which your Microsoft Excel files are stored and retrieved. | `Azure Blob Storage` |
| [`SSLMode` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_SSLMode.htm) | Mandatory | The authentication mechanism to be used when connecting to the FTP or FTPS server. | `IMPLICIT` |
| [`URI` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_URI.htm) | Mandatory | The Uniform Resource Identifier (URI) for the Excel resource location. | — |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_AuthScheme.htm) | Recommended | The type of authentication to use when connecting to remote services. | `AzureAD` |
| [`InitiateOAuth` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_InitiateOAuth.htm) | Recommended | Specifies the process for obtaining or refreshing the OAuth access token, which maintains user access while an authenticated, authorized user is working. | `REFRESH` |
| [`OAuthClientId` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_OAuthClientId.htm) | Recommended | Specifies the client Id that was assigned when the custom OAuth application was created. (Also known as the consumer key.) This ID registers the custom application with the OAuth authorization server. | — |
| [`OAuthClientSecret` ↗](https://cdn.cdata.com/help/RXK/jdbc/RSBExcel_p_OAuthClientSecret.htm) | Recommended | Specifies the client secret that was assigned when the custom OAuth application was created. (Also known as the consumer secret). This secret registers the custom application with the OAuth authorization server. | — |

<!-- END GENERATED:configuration -->

## Networking

To allow the source to connect to your storage system, add a [network egress policy](/docs/foundry/administration/configure-egress/) for its storage and authentication endpoints. The required endpoints depend on the selected `ConnectionType`, `AuthScheme`, storage account, and region.

If the storage system is not directly reachable from Foundry, configure an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) and ensure the agent host can reach the required endpoints.

<!-- BEGIN GENERATED:oauth -->

## OAuth 2.0 authentication

This connector supports OAuth 2.0 authentication. Follow the [OAuth 2.0 guidance for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#oauth-20-authentication) to configure and authorize the connection.

<!-- END GENERATED:oauth -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->

## Writing data

To write workbook data at the file level, use the connector for the storage system that holds the workbook. To write relational rows through the Microsoft Excel connector, use [table exports](#table-exports).

Import the storage source into an [external transform](/docs/foundry/data-connection/external-transforms/) or an [external function](/docs/foundry/data-connection/external-functions/). Download the workbook, modify it in memory with a library such as [`openpyxl` ↗](https://openpyxl.readthedocs.io/), and upload the updated file to the same location. See [Use S3 sources in code](/docs/foundry/available-connectors/amazon-s3/#use-s3-sources-in-code) for an example of uploading a file to Amazon S3.

Before uploading an updated workbook, configure the storage source:

* To allow exports, open **Connection settings > Export configuration**, turn on **Enable exports to this source**, and select the markings permitted for export. See [export controls](/docs/foundry/data-connection/export-overview/).
* For uploads from a function, turn on **Enable exports to this source without markings validations**.
* To write the updated file, use credentials with write access to its location. For Microsoft Graph, delegated access can use [`Files.ReadWrite` ↗](https://learn.microsoft.com/en-us/graph/permissions-reference#filesreadwrite). Application access requires an appropriate application permission, such as `Files.ReadWrite.All`, with administrator consent.

## Use Microsoft Excel workbooks in code

Use the connector for the workbook's storage system to download its bytes. The examples below show how to read and update those bytes with [`openpyxl` ↗](https://openpyxl.readthedocs.io/). Add `openpyxl` to your Python repository's dependencies.

The storage connector owns authentication, network egress, and the download and upload calls. For example, see [Use S3 sources in code](/docs/foundry/available-connectors/amazon-s3/#use-s3-sources-in-code). Pass the downloaded bytes to these helpers, then upload the bytes returned by the update helper to the same file location.

### Read worksheet rows

This helper uses the first row as column names and returns the non-empty rows that follow it. With `data_only=True`, formula cells contain their last stored values instead of formula text.

```python
from io import BytesIO
from typing import Any

from openpyxl import load_workbook


def read_worksheet_rows(
    workbook_bytes: bytes,
    worksheet_name: str,
) -> list[dict[str, Any]]:
    workbook = load_workbook(
        BytesIO(workbook_bytes),
        read_only=True,
        data_only=True,
    )
    try:
        worksheet = workbook[worksheet_name]
        rows = worksheet.iter_rows(values_only=True)
        raw_headers = next(rows, None)
        if raw_headers is None:
            return []

        headers = [
            str(header) if header is not None else f"column_{index + 1}"
            for index, header in enumerate(raw_headers)
        ]
        return [
            dict(zip(headers, row))
            for row in rows
            if any(value is not None for value in row)
        ]
    finally:
        workbook.close()
```

### Update a workbook cell

This helper changes one cell and returns the updated workbook bytes.

:::callout{theme="warning" title="Updating a workbook replaces file contents"}
Test the complete download, update, and upload workflow on a copy. Uploading the returned bytes replaces the remote workbook, and `openpyxl` may not preserve workbook features that it does not support. Use an `.xlsx` copy rather than a macro-enabled `.xlsm` workbook.
:::

```python
from io import BytesIO
from typing import Any

from openpyxl import load_workbook


def update_workbook_cell(
    workbook_bytes: bytes,
    worksheet_name: str,
    cell_reference: str,
    value: Any,
) -> bytes:
    workbook = load_workbook(BytesIO(workbook_bytes))
    try:
        workbook[worksheet_name][cell_reference] = value
        output = BytesIO()
        workbook.save(output)
        return output.getvalue()
    finally:
        workbook.close()
```

## Limitations

* **`.xlsm` workbooks are read-only.** The driver supports [read operations only ↗](https://cdn.cdata.com/help/RXK/jdbc/pg_startedintroj.htm) against macro-enabled workbooks. Round-trip a copy saved as `.xlsx` instead.
* **The legacy `.xls` format is not supported.** Only the Office Open XML formats that Microsoft Excel 2007 and later produce can be read.
* To check that your editing library preserves the workbook's contents, test the download, edit, and upload workflow on a copy first. For example, [`openpyxl` does not preserve all workbook features ↗](https://openpyxl.readthedocs.io/en/stable/tutorial.html#loading-from-a-file), including some shapes.
