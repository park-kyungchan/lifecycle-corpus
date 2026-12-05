---
title: "Documentation | SAP > SAP (Custom source)"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/sap-custom-source/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SAP (Custom source)

The SAP (Custom source) connector allows you to connect Foundry to SAP systems using a manually configured source with the `magritte-sap-source` connector type. This connector uses a custom YAML-based setup rather than the guided configuration available in newer SAP connectors.

:::callout{theme="success"}
New SAP integrations should use the [SAP ERP](/docs/foundry/available-connectors/sap-erp/) or [SAP SLT](/docs/foundry/available-connectors/sap-slt/) connectors. These connectors use a newer, more performant API to read data from SAP and provide a guided setup experience. The SAP (Custom source) connector is intended for existing integrations set up before those connector types were available. <br><br>
Using the SAP (Custom source) connector requires the installation of the [Palantir Foundry Connector 2.0 for SAP Applications add-on](/docs/foundry/sap/overview/) on the target SAP application layer.
:::

## Supported capabilities

| Capability | Status |
|------------|--------|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| Streaming syncs | 🟡 Beta |
| Webhooks | 🟢 Generally available |
| [Bulk writeback](#write-back-multiple-records) | 🟢 Generally available |

## Setup

1. Open the [Data Connection](/docs/foundry/data-connection/overview/) application and select **+ New Source** in the upper right corner of the screen.

2. Select **Add Custom Source**.

3. Give the source a name and location.

4. In the custom YAML section, enter the source definition:

   ```yaml
   type: magritte-sap-source
   url: https://<host>:<port>/sap/palantir
   usernamePassword: <username>:{{password}}
   ```

   * `<host>` is the hostname of the SAP application server.
   * `<port>` is the HTTPS (or HTTP) port for the Internet Communication Manager (ICM).
   * The username and password are those of the technical user created for Foundry when installing the [Connector](/docs/foundry/sap/install-sap-connector/).

   :::callout{theme="warning"}
   Enter `{{password}}` exactly as shown. After saving, enter the password value under **Encrypted values** on the right side of the dialog.
   :::

5. Select **Save**.

Learn more about [setting up a connector](/docs/foundry/data-connection/set-up-source/) in Foundry.

### Enable streaming syncs (SLT only)

To support streaming syncs, the source must be configured with an explicit SLT connection type. Add the `connectionType` parameter to the source YAML:

```yaml
type: magritte-sap-source
url: https://<host>:<port>/sap/palantir
usernamePassword: <username>:{{password}}
connectionType:
  type: slt
  slt:
    context: <context>
```

The `context` value is the unique identifier of the RFC connection between the SLT Replication Server and the source ERP system. Learn more about [configuring SLT](/docs/foundry/sap/configure-sap-slt/#slt-configuration).

### Connect through SAP Data Accelerator

You can route an existing SAP (Custom source) connection through [SAP Data Accelerator](/docs/foundry/sap/data-accelerator/). This requires a Foundry worker, SAP-side setup, an assigned client certificate, and egress policies for both the control plane and data plane. Follow the [SAP Data Accelerator setup instructions](/docs/foundry/sap/data-accelerator/#before-you-begin) to configure these prerequisites.

Add `controlPlaneUrl` and, if needed, `locationId` as top-level fields in the source YAML:

```yaml
type: magritte-sap-source
url: https://<virtual-host>:<virtual-port>/sap/palantir
usernamePassword: <username>:{{password}}
controlPlaneUrl: https://<tenant>.sharing.hdl.<region>.hanacloud.ondemand.com
locationId: <cloud-connector-location-id>
```

Set the host and port in `url` to the virtual host and virtual port mapped in your SAP Cloud Connector. Keep the SAP add-on endpoint path and authentication settings. Set `controlPlaneUrl` to your SAP Data Accelerator control plane URL, which must use HTTPS. Omit `locationId` unless you need to select a Cloud Connector when more than one is registered against the same SAP Data Accelerator tenant.

Remove any `proxy` field before setting `controlPlaneUrl`; SAP Data Accelerator and a proxy cannot be configured on the same source. If you omit `controlPlaneUrl`, the source keeps its existing connection behavior.

## Source configuration

The following parameters can be configured on the source.

| Parameter | Required | Default | Description |
|-----------|:--------:|:-------:|-------------|
| `url` | Yes | | Base URL of the SAP add-on service endpoint. When using SAP Data Accelerator, use the virtual host and virtual port mapped in your SAP Cloud Connector. |
| `usernamePassword` | Yes | | Username and password of the technical user created for Foundry. |
| `controlPlaneUrl` | No | None | SAP Data Accelerator control plane URL. Must use HTTPS. Setting this field enables [SAP Data Accelerator connectivity](#connect-through-sap-data-accelerator) and cannot be combined with `proxy`. Omit it to keep the existing connection behavior. |
| `locationId` | No | None | SAP Cloud Connector Location ID to use with `controlPlaneUrl`. Required only when more than one Cloud Connector is registered against the same SAP Data Accelerator tenant. |
| `useKernelJsonSerialization` | No | `false` | Use kernel JSON serialization for paginated data. Incompatible with `useTsvFormat: true`. |
| `useTsvFormat` | No | `false` | Use TSV format for paginated data instead of JSON. |
| `output` | No | 50,000 rows | Maximum Parquet file size (rows or bytes) per request. Can also be [overridden per sync](#advanced-yaml-parameters). |
| `convertDatesToStrings` | No | `false` | Ingest all dates as strings for all syncs under this source. |
| `proxy` | No | None | Proxy configuration for connecting to SAP. Cannot be combined with `controlPlaneUrl`. |
| `cacheConfigurations` | No | None | Cache timeout configuration per SAP object type. |

## Networking and connectivity

Make sure to properly configure [egress policies](/docs/foundry/data-connection/set-up-source/#configure-network-access) to allow Foundry to reach the SAP system. For on-premises SAP environments, [agent proxy policies](/docs/foundry/data-connection/agent-proxy/) are typically required to route traffic correctly.

Many SAP systems use custom-signed certificates, which can cause SSL handshake exceptions when configuring the connection for the first time. Make sure you have the correct custom certificates from your system and [add them to the source](/docs/foundry/data-connection/set-up-source/#optional-add-certificates).

## Source exploration

Once the source has been created, use the SAP Source Explorer for interactive exploration.

1. Navigate to the source and select **Explore and create syncs**. <br><br>
   ![Explore SAP Source button on the source overview page.](/docs/resources/foundry/available-connectors/sap-source-explore.png) <br><br>
2. For remote and SLT connections, select the appropriate context. <br><br>
   ![SAP Explorer landing page with context selection.](/docs/resources/foundry/available-connectors/sap-explorer-landing.png) <br><br>
3. Select the tables or modules of interest and add them to the graph. <br><br>
   ![SAP Explorer graph showing selected tables and relationships.](/docs/resources/foundry/available-connectors/sap-explorer-graph.png) <br><br>

## Batch syncs

### Create a sync

Create a sync for each SAP object you want to extract to Foundry.

:::callout{theme="warning"}
The sync configuration UI has two modes: **Basic** and **Advanced**. The **Advanced** tab exposes the full sync definition as YAML and is required for some object types and configuration parameters documented below. You can switch back to the Basic view, but any YAML properties that have no UI equivalent will not be displayed and will be lost.
:::

1. From the source overview page, select **+ New** next to batch sync.
2. Configure the standard settings: name, target dataset, and schedule.
3. Set **Transaction type** to one of the following options:
   * **APPEND** — for incremental updates. See [Incremental syncs](#incremental-syncs) for details.
   * **SNAPSHOT** — for a full load.
4. Select an **SAP object type** (see [SAP object types](#sap-object-types) below).
5. If using SLT or connecting to a remote system, select a **Context**. See [Install a remote agent](/docs/foundry/sap/install-sap-remote-agent/) for details on contexts.
6. Enter the **Object name**. As you type, the field suggests matching objects based on the selected SAP object type.
7. If configuring an incremental sync, provide an **Incremental field**.
8. Optionally, configure additional parameters in the **Extras** tab.

![Sync configuration details showing object type, context, and object name fields.](/docs/resources/foundry/available-connectors/sync_details.png)

### SAP object types

The following object types are available from the **SAP object type** dropdown in the sync configuration UI.

| Object type | Description |
|-------------|-------------|
| **ERP Table** | Extracts data from any ERP table or view in the SAP ABAP data dictionary, including custom Z\* tables. |
| **BW InfoProvider** | Extracts data from a BW InfoProvider (InfoCube, DataStore object, or MultiProvider). All SAP BW authorization concepts are inherited. |
| **BW BEx Query** | Runs a BEx query in a BW system. See [BEx query configuration](#bex-query-configuration) below. |
| **SLT** | Extracts data from an SLT Operational Delta Queue (ODQ). SLT is a trigger-based replication tool with a built-in CDC mechanism. Requires a **Context**. |
| **BW Content Extractor** | Runs an ERP Business Content extractor — ready-to-use structures with built-in business logic and CDC mechanisms. Use `APPEND` for extractors that support delta extraction. See [Configure extractors](/docs/foundry/sap/configure-extractors/). |
| **Function** | Runs a remote-enabled function or BAPI in an ERP or BW system. See [Function configuration](#function-configuration) below. |
| **ERP Table Data Model** | Reads the relationships between ERP tables based on a primary key/foreign key model. Use the `depth` parameter to control how many levels of relationships to follow. |
| **Remote ERP Table** | Extracts data from an ERP table in a remote ERP system. Requires a **Context** to identify the remote system. |
| **Remote BW InfoProvider** | Extracts data from a BW InfoProvider in a remote BW system. Requires a **Context**. |
| **Remote BW BEx Query** | Runs a BEx query in a remote BW system. Requires a **Context**. |
| **Remote Function** | Runs a remote-enabled function in a remote ERP or BW system. Requires a **Context**. |
| [**Transaction codes**](#transaction-codes) | Extracts data from SAP reports using ABAP List Viewer (ALV). Advanced tab only. |
| [**HANA views**](#hana-views) | Extracts data from HANA Views enabled in the SAP application layer. Advanced tab only. |
| [**CDS views**](#cds-views) | Extracts data from ABAP CDS (Core Data Services) Views. Advanced tab only. |

Remote object types require a **Context** value that identifies the remote system. Learn more about [remote connections](/docs/foundry/sap/architecture/#connecting-to-a-remote-sap-erp-system-via-a-gateway).

#### BEx query configuration

BEx is a multidimensional query framework built on SAP BW InfoProviders. BEx queries use standard SAP BW access methods and inherit all SAP BW authorization concepts. They represent business logic applied to InfoProvider views.

:::callout{theme="warning"}
If the BEx query has dynamic columns (a characteristic on columns with key figures such that every key figure is repeated along with the characteristic value), this creates a dynamic output. Dynamic columns are not supported by Foundry — adjust your query accordingly.
:::

When you select **BW BEx Query** as the object type, the sync editor shows a dedicated BEx query builder with the following options:

| Option | Description |
|--------|-------------|
| **Use Technical Names** | Toggles between technical and human-readable (language-dependent) column names. |
| **Drop columns** | Removes key characteristics from the output. |
| **Free characteristics** | Adds free characteristics (as defined in the BEx query) to the output. |
| **Filter** | Filters data after the query is run (post-query filter). |
| **BEx Query Input Variables** | Provides filter values for BEx query input variables. |

For BEx paging configuration, see [Advanced YAML parameters](#advanced-yaml-parameters) in the sync parameters section.

#### Function configuration

SAP function modules can both extract data from and write data back to an SAP system. The Connector can only extract data from functions that have at least one tabular output parameter.

The Foundry technical user requires the following authorization roles to extract function results:

* `/PALANTIR/SERVICE_USER`
* `/PALANTIR/CONTENT_FUNCTION_ALL`
* Any authorization role or object required to run the specific function

If a function returns more than one output parameter, use the `paramName` parameter to specify which output to write to the Foundry dataset:

```yaml
type: magritte-sap-source-adapter
sapType: function
obj: BAPI_USER_GETLIST
paramName: USERLIST
```

Input parameters can be configured using `inputParams`. Three value types are supported:

| Type | YAML syntax |
|------|-------------|
| Single value | `PARAM_NAME: 'value'` |
| Structure (dictionary) | `PARAM_NAME: '{"FIELD1": "value1", "FIELD2": "value2"}'` |
| Table (list of dictionaries) | `PARAM_NAME: '[{"FIELD1": "value1"}, {"FIELD1": "value2"}]'` |

Example with a table-type input parameter:

```yaml
type: magritte-sap-source-adapter
sapType: function
obj: EM_GET_NUMBER_OF_ENTRIES
inputParams:
  IT_TABLES: '[{"TABNAME":"TSTC"}]'
paramName: IT_TABLES
```

#### Advanced-only object types

The following object types are not available from the dropdown and must be configured from the **Advanced** tab.

##### Transaction codes

Extracts data generated by SAP reports. Only reports using ABAP List Viewer (ALV) are supported.

By transaction code name:

```yaml
type: magritte-sap-source-adapter
sapType: tcode
obj: ZTEST_ALV
```

By program name:

```yaml
type: magritte-sap-source-adapter
sapType: tcode
obj: RSUSR200
programType: program
```

The following optional parameters can be added to the sync YAML:

| Parameter | Description |
|-----------|-------------|
| `filter` | Passes user inputs for selection screen variables. Does not filter output fields arbitrarily. |
| `selectionVariant` | Passes a predefined selection screen variant. If combined with `filter`, the `filter` values overwrite matching variant values. |
| `outputVariant` | Passes the layout name of the program. Only supported for programs with a layout parameter defined on SAP's selection screen. |
| `ingestionType: spool` | Sends the report output to a printer queue before ingesting. Recommended for large reports that exceed SAP's internal table limits. When set, all columns are ingested as type `String`. |

##### HANA views

Extracts data from HANA Views enabled in the SAP application layer. See [Ingest HANA views from SAP](/docs/foundry/sap/ingest-hana-views/) for prerequisites.

For new integrations, use the [SAP ERP connector](/docs/foundry/available-connectors/sap-erp/) where HANA View is available as a selectable object type in the sync configuration UI.

```yaml
type: magritte-sap-source-adapter
sapType: hanaview
obj: ZEXT_SBOOK
```

##### CDS views

Extracts data from ABAP CDS (Core Data Services) Views. ABAP CDS defines semantic data models on the central database of the application server.

:::callout{theme="neutral"}
Extracting data from parametrized CDS views is not currently supported.
:::

### API version (SLT only)

Batch syncs that use the **SLT** SAP object type extract data through one of two APIs, selected in the **API version** card of the sync editor:

* **OData:** Uses SAP's [ODP-based data extraction via OData ↗](https://help.sap.com/docs/SAP_NETWEAVER_750/ccc9cdbdc6cd4eceaf1e5485b1bf8f4b/11853413cf124dde91925284133c007d.html). Requires SAP add-on version 2.34 (SP34) or later with the `PALODATA` component, and SAP\_BASIS 7.50 SP09 or later. We recommend SP39 Fix Pack 4 or later. In the **Advanced** tab, this selection appears as `isOdata: true`.
* **ODP:** Uses SAP's ODP Data Replication API over RFC (ODP-RFC).

:::callout{theme="warning"}
SAP is restricting access to the ODP-RFC API, as described in [SAP Note 3255746 ↗](https://me.sap.com/notes/3255746). SLT syncs that use the **ODP** API will fail once SAP's security patch, which rejects unauthorized ODP-RFC calls, is applied to your SAP system. Migrate these syncs to **OData**.
:::

OData syncs require a **Context**, support only `pointer` as the **Incremental field**, and do not support some legacy settings such as `filter`. To create new SLT syncs with OData or migrate existing SLT syncs in place, follow [Use OData for SAP SLT syncs](/docs/foundry/sap/migrate-slt-to-odata/). The guide also lists the [SAP (Custom source) configuration requirements](/docs/foundry/sap/migrate-slt-to-odata/#sap-custom-source-configuration-requirements).

Other SAP object types do not use this setting.

### Incremental syncs

Incremental syncs are stateful syncs that enable append-style transactions from the same table. To enable incremental syncs, set **Transaction type** to **APPEND**.

The following incremental types are available:

| Incremental type | Description |
|-----------------|-------------|
| **Single field** | Imports rows where a single field is greater than or equal to the largest value already imported. |
| **Multiple fields** | Same as single field but combines multiple fields with an OR operator. Useful when both "created" and "last updated" timestamp fields exist. Separate fields with a comma. |
| **Concatenate fields** | Same as multiple fields but concatenates fields together rather than combining with OR. Useful when separate "last updated date" and "last updated time" fields exist. |
| **Use change document table** | Imports rows based on updates in SAP's change document tables (CDHDR and CDPOS). Useful when the target table lacks a monotonically increasing field. Inserts may not be captured for some objects. |
| **Use twin or twinjoin table** | Imports rows from the target table when a field in a separate "twin" table meets the incremental condition. A twinjoin table allows the target to be a join of multiple tables. |

The table below shows which incremental types are supported per object type:

| Object type | Single field | Multiple fields | Concatenate fields | Change document table | Twin table | SAP built-in | Replication | Request based |
|-------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Table | ✓ | ✓ | ✓ | ✓ | ✓ | | | ✓ |
| Remote Table | ✓ | ✓ | ✓ | ✓ | ✓ | | | ✓ |
| InfoProvider | ✓ | ✓ | | | | | | ✓ |
| Remote InfoProvider | ✓ | ✓ | | | | | | ✓ |
| SLT | | | | | | | ✓ | |
| Extractor | | | | | | ✓ | | |

:::callout{theme="neutral"}
Incremental updates are not supported for BEx queries or Functions. All syncs for these object types are full extracts.
:::

The incremental field should ideally be a monotonically increasing value. The system uses a "greater than or equal to" comparison to avoid missing data if a sync runs midway through a given date. As a result, duplicate values may appear in the Foundry dataset and should be removed as a first step in the transformation pipeline.

For table-type incremental syncs, use the `maxRowsPerSync` setting (configured via the **Advanced** tab) to bound the approximate number of rows returned per run. This is useful for splitting the initial sync of a large table into a series of smaller, more resilient runs when intermittent issues such as network failures may disrupt long-running syncs. See [Advanced YAML parameters](#advanced-yaml-parameters) for configuration details.

#### Twin table configuration

The **Incremental Twin Table** setting specifies the twin table. The **Incremental Twin Mapping** setting defines the join conditions between the primary and twin tables.

![Twin table incremental configuration showing VBAP as the primary table and VBAK as the twin table.](/docs/resources/foundry/available-connectors/twin_incremental.png)

Mapping syntax:

```
{PRIMARY_TABLE_NAME}-{FIELD_NAME}={TWIN_TABLE_NAME}-{FIELD_NAME}
```

Multiple join conditions can be combined with a semicolon (AND operator).

#### Request-based incremental for InfoProviders

In SAP BW, DSOs and InfoCubes are loaded using Data Transfer Processes (DTPs). Each DTP creates a loading request, and the Connector uses these requests to capture changed data.

:::callout{theme="warning"}
This feature is only supported for non-compressed requests. Requests must not be compressed before loading to Foundry. If a request is compressed before loading, the sync will fail and the initial load must be repeated.
:::

Configure via the **Advanced** tab:

```yaml
type: magritte-sap-source-adapter
sapType: infoprovider
obj: <technical-name-of-infoprovider>
incrementalType: REQUEST
```

#### Reset incremental state

To force a full reload and re-initialize incremental ingest, add the **Reset incremental state** optional property to the sync and turn it on. Foundry sets the transaction type to **SNAPSHOT** and locks the incremental settings. Run the sync once, then turn **Reset incremental state** off, which sets the transaction type back to **APPEND**.

If the **Reset incremental state** optional property is not available, use the **Advanced** tab instead:

1. Switch to the **Advanced** tab in the sync configuration.
2. Add `resetIncrementalState: true` to the YAML.
3. Set the transaction type to **SNAPSHOT** (keep any `incremental*` parameters in place).
4. Run the sync. This performs a full snapshot, replacing all files in the dataset.
5. Remove `resetIncrementalState: true` from the YAML.
6. Set the transaction type back to **APPEND**.

Subsequent syncs will resume incremental appends as normal.

### Sync parameters

The following parameters are available in the **Extras** tab or via the **Advanced** YAML view.

#### General parameters

| Parameter | Applicable to | Description |
|-----------|--------------|-------------|
| **Drop columns** | ERP Table, Remote ERP Table | Excludes selected columns before extraction. Improves performance and prevents ingestion of sensitive or unnecessary fields. |
| **Timestamp** | All | Adds `/PALANTIR/TIMESTAMP` (sync run time) and `/PALANTIR/ROWNO` (record order within a sync) columns. Useful for deduplicating records downstream. `/PALANTIR/ROWNO` is only meaningful when using SLT or CDPOS/CDHDR incremental mode — a higher value indicates a more recent change. |
| **Page size** | All | Rows returned per page. Default is 50,000. Values below the default have no effect; reducing the default requires a system call to the SAP add-on. |
| **Retry count** | All | Number of retries when a request fails due to a resource shortage. |
| **Retry delay** | All | Delay in seconds between retry attempts. |
| **Param name** | Function | Selects which output table to write to the Foundry dataset when a function returns multiple output parameters. |
| **Depth** | ERP Table Data Model | Number of relationship levels to follow. Use `1` for first-order, `2` for second-order, and so on. |
| **Trace logging** | All | Set to **On** to enable trace logging for this sync. |
| **Fetch option** | SLT | **XML** fetches using zipped data (faster). **Direct** fetches as a string. Use Direct if you encounter data content errors with XML. |
| [**Debug logging**](#debug-logging) | All | Enables debug logging. Starts a background process in SAP for the sync duration — can drain resources. Use with caution. |
| [**Continuous resource check**](#continuous-resource-check) | All | Controls whether all paging requests or only the initial request are subject to a resource check. |
| [**Resource check**](#resource-check) | All | Disabling removes all resource checks. Can put excess load on SAP. Use with caution. |
| [**Filter**](#filter) | All | Filters extracted data using SAP field values and operators. Supports [dynamic filter keywords](#dynamic-filters). |
| [**Advanced YAML parameters**](#advanced-yaml-parameters) | Varies | `maxRowsPerSync`, `bexSettings`, `ignoreUnexpectedValues`, `outputSettingsOverride`. |

#### Debug logging

:::callout{theme="warning"}
Debug logging starts a background process in the SAP system that runs during the sync. This can drain resources and impact other users. Use with caution.
:::

Set to **On** to enable debug logging for this sync.

#### Continuous resource check

When **On**, all paging requests are subject to a resource check (memory, CPU). When **Off**, only the initial page request is checked. See [performance parameters](/docs/foundry/sap/install-sap-connector/#performance-parameters) for details.

#### Resource check

:::callout{theme="warning"}
Disabling the resource check causes syncs to run regardless of available memory, CPU, and processes. This can put excess load on the SAP system. Use with caution.
:::

Set to **Off** to disable all resource checks for this sync.

#### Filter

Filters the data extracted from SAP. All field names must match the data dictionary.

| Operator | Meaning |
|----------|--------|
| `,` | OR |
| `;` | AND |
| `:` | Between |
| `=` | Equals |
| `!=` | Not equals |
| `>`, `>=`, `<`, `<=` | Comparison |
| `*` | Wildcard |

Examples:

* Price between 500 and 650: `PRICE=500:650`
* Customer A, B, or C: `CUSTOMER=A,B,C`
* Price between 500 and 650 AND customer A, B, or C: `PRICE=500:650;CUSTOMER=A,B,C`
* Material starting with PAL, DIS, or SAP: `MATERIAL=PAL*,DIS*,SAP*`
* Date on or after 9 August 2019 (format YYYYMMDD): `DATE>=20190809`

#### Dynamic filters

Dynamic filters use special keywords and functions to create more flexible filter expressions. Available from add-on version SP26 and later.

**Fixed keywords**

| Keyword | Description |
|---------|-------------|
| `[CURRENTYEAR]` | Current year in `YYYY` format. |
| `[TODAY]` | Today's date in `YYYYMMDD` format. |
| `[LASTDAYOFMONTH]` | Last day of the current month in `YYYYMMDD` format. |
| `[LASTDAYOFLASTMONTH]` | Last day of the previous month in `YYYYMMDD` format. |
| `[FIRSTDAYOFMONTH]` | First day of the current month in `YYYYMMDD` format. |
| `[FIRSTDAYOFLASTMONTH]` | First day of the previous month in `YYYYMMDD` format. |

**Date calculation functions**

| Function | Description |
|----------|-------------|
| `[ADDDAY]` | Adds days to the selected date. Example: `[ADDDAY(22102022,1)]` → `23102022`. |
| `[ADDMONTH]` | Adds months to the selected date. |
| `[ADDYEAR]` | Adds years to the selected date. |
| `[GETMONTH]` | Returns the month of the selected date as a 2-digit value (01–12). |
| `[GETDAY]` | Returns the day of the month as a 2-digit value. |
| `[GETYEAR]` | Returns the year of the selected date. |

Functions can be used directly with fixed keywords or nested:

* Single function: `[ADDDAY([TODAY], 1)]`
* Nested: `[GETDAY([ADDDAY([FIRSTDAYOFMONTH], -1)])]`

Examples:

* Records after today: `BUDAT>[TODAY]`
* Records after the last day of the previous month: `BUDAT>[ADDDAY([FIRSTDAYOFMONTH], -1)]`

#### Advanced YAML parameters

The following parameters require the **Advanced** tab and have no Basic view equivalent.

* `maxRowsPerSync` (SLT and table-type incremental syncs): Limits the number of rows returned per sync run (approximate). Useful for splitting the initial sync of a very large table into smaller runs:

```yaml
maxRowsPerSync: 500000
```

* `bexSettings` (BEx only): Configures BEx query paging. Available from Connector version SP22 onward:

```yaml
bexSettings:
  bexPaging: true
  bexMemberLimit: 10
```

* `bexPaging`: Enables paging using automatically generated filters. Default is `false`.
* `bexMemberLimit`: Threshold for filter candidate selection. InfoObjects with more members than this value are excluded from filter generation. Default is `200`. Minimum is `2`.

-`ignoreUnexpectedValues`: If a sync fails with `Unexpected value encountered in SAP data Failed to parse value XXX in field YYY`, a date or number value cannot be parsed. To continue syncing and set unparsable values to null:

```yaml
ignoreUnexpectedValues: true
```

A warning is logged at the end of the sync with a summary of parse exceptions.

:::callout{theme="warning"}
This setting has no Basic view equivalent. If you switch back to the Basic view, this setting will be lost.
:::

-`outputSettingsOverride`: Overrides the source-level Parquet file size setting for a specific sync:

```yaml
outputSettingsOverride:
  maxFileSize:
    type: rows
    rows:
      max: 10000
```

```yaml
outputSettingsOverride:
  maxFileSize:
    type: bytes
    bytes:
      approximateMax: 400MB
```

:::callout{theme="warning"}
Specifying a maximum size in bytes is approximate — the resulting file sizes may be slightly smaller or larger. The byte value must be at least twice the in-memory buffer size of the Parquet writer, which defaults to 128 MB.
:::

## Streaming syncs

:::callout{theme="neutral" title="Beta"}
Streaming syncs from SAP are in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

Streaming syncs are only supported for connections [via an SAP SLT Replication Server](/docs/foundry/sap/architecture/#connecting-to-an-sap-erp-system-via-an-sap-slt-replication-server) and require a source configured with an explicit SLT connection type (see [Enable streaming syncs](#enable-streaming-syncs-slt-only) above).

Each streaming sync creates and subscribes to its own Operational Delta Queue (ODQ) in the SLT Replication Server. Foundry polls the queue periodically (default interval: 1 second):

* If the queue is empty, no further requests are made until the next poll.
* If there are 50,000 records or fewer on the queue, they are consumed synchronously.
* If there are more than 50,000 records, consumption is paginated.

For lowest latency, the SLT Replication Server should have at least as many available dialog work processes as there are active streaming syncs.

### Create a streaming sync

1. Open the SAP source. On the **Overview** page, scroll down to the streaming syncs table and select **+ Create streaming sync**. <br><br>
   ![Streaming syncs table with the create streaming sync button.](/docs/resources/foundry/available-connectors/sap-create-streaming-sync.png) <br><br>

2. Enter the name of the SAP table to stream. <br><br>
   ![Streaming sync settings showing the table name input.](/docs/resources/foundry/available-connectors/sap-streaming-sync-settings.png) <br><br>

3. Under **API version**, select **OData**. See [Streaming sync API version](#streaming-sync-api-version) below.

4. Choose a location for the output streaming dataset. <br><br>
   ![Output dataset location picker for the streaming sync.](/docs/resources/foundry/available-connectors/sap-streaming-output-dataset.png) <br><br>
   :::callout{theme="warning"}
   Before proceeding, ensure the preview pane at the bottom of the screen has finished loading. The schema for the streaming dataset is derived from this preview. In some cases, the preview may only display the schema without data — this is sufficient.
   :::

5. Select **Create streaming sync**. You can choose to start the stream immediately or start it manually after creation. <br><br>
   ![Create streaming sync button in the upper right corner.](/docs/resources/foundry/available-connectors/sap-create-streaming-sync-button.png) <br><br>

:::callout{theme="success"}
To ensure a stream automatically restarts after Data Connection agent or SAP system downtime, [set a schedule](/docs/foundry/building-pipelines/create-schedule/) on the streaming dataset with a 1-minute time trigger.
:::

### Streaming sync API version

Streaming syncs can use the **OData** or **ODP** API, selected in the **API version** card of the streaming sync editor. New streams default to **OData** when the add-on supports it. The OData API has the same SAP prerequisites as [batch syncs](#api-version-slt-only).

The streaming sync editor also provides the following settings:

* **Force snapshot:** Starts the stream with a full initial load of the table before polling for changes. Use this setting once when migrating a stream from ODP to OData, or when the SLT trigger or pointer has been lost, then turn it off.
* **Reset queue registration:** Available for OData streams. Resets the stream's own OData subscription; it cannot take over a subscription held by another sync. Keep this setting off. While a stream runs, the setting is sent with every polling request, so the stream can repeatedly re-initialize. Use **Force snapshot** to re-initialize a stream instead.

If **Force snapshot** is left on, the stream reloads the full table each time it restarts, including restarts triggered by a schedule. To resolve a conflict with another sync's subscription, see [Subscription conflicts](/docs/foundry/sap/migrate-slt-to-odata/#subscription-conflicts). To migrate an existing stream from ODP to OData, follow [Use OData for SAP SLT syncs](/docs/foundry/sap/migrate-slt-to-odata/#migrate-an-existing-streaming-sync-from-odp-to-odata).

### Throughput and partition keys

Switching the throughput setting from **Normal** to **Very high** may improve performance but increases the number of partitions used. When more than one partition is used, partition keys must be set to guarantee ordering between unique records from SAP. These keys should correspond to the primary key of the table in SAP.

## Webhooks

SAP webhooks allow you to write data back to SAP by invoking function modules — typically BAPIs (Business Application Programming Interfaces) — from Foundry. See [Webhooks](/docs/foundry/data-connection/webhooks-overview/) for an overview of how to set up a webhook.

:::callout{theme="success"}
SAP webhooks support [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker) connections in Foundry-managed cloud compute. We recommend this runtime for SAP webhooks instead of executing them through a [data connection agent](/docs/foundry/data-connection/core-concepts/#agents). Existing SAP sources configured on a Foundry worker automatically benefit from cloud execution with no migration required; SAP sources running on a data connection agent should be [switched to a Foundry worker](/docs/foundry/data-connection/foundry-worker-vs-agent-worker/#switch-source-from-agent-worker-to-foundry-worker) to take advantage of cloud-executed webhooks.
:::

The webhook **Task body** is a JSON document, authored using [Handlebars ↗](https://handlebarsjs.com/) syntax, that names the SAP function module to call, provides its inputs, and selects the output to return.

### Task body fields

| Field | Required | Type | Description |
|-------|:--------:|------|-------------|
| `function-name` | Yes | String | The SAP function module or BAPI to call, for example `BAPI_SALESORDER_CHANGE`. |
| `inputs` | No | Object, or array of objects | The function's input parameters. Provide one object to write back a single record, or an array of objects to write back several records in one call. Omit if the function does not require inputs. |
| `output` | No | String, or array of strings | The output variable to return. Provide one variable name, or an array of names to return several. |
| `commit` | No | Boolean | Whether to commit the change. Omit to commit (the default); set to `false` to suppress the commit. Standard BAPIs require a commit to persist their changes. |
| `parallel` | No | Object | Selects parallel writeback and optionally tunes its execution. See [Write back multiple records](#write-back-multiple-records). |
| `remote` | No | Object | Targets a remote SAP system. Contains a `context` string that identifies the system, for example `{ "context": "<SAP_CONTEXT_NAME>" }`. |
| `api-version` | No | Integer | The SAP add-on API version. Defaults to `1`; set to `2` to use the version 2 features. See [SAP add-on compatibility](#sap-add-on-compatibility). |

### Write back a single record

The following example invokes `BAPI_SALESORDER_CHANGE` to modify the purchase date on a sales document and returns the SAP `RETURN` table. To target a remote SAP system, add a `remote` block naming the system context:

```json
{
    "function-name": "BAPI_SALESORDER_CHANGE",
    "inputs": {
        "SALESDOCUMENT": {{json sales-doc-id}},
        "ORDER_HEADER_IN": { "PURCH_DATE": {{json purchase-date}} },
        "ORDER_HEADER_INX": { "UPDATEFLAG": "U", "PURCH_DATE": "X" }
    },
    "output": "RETURN",
    "remote": { "context": "<SAP_CONTEXT_NAME>" },
    "api-version": 2
}
```

### Write back multiple records

:::callout{theme="neutral"}
Bulk and parallel writeback do not support [OAuth 2.0 authentication](/docs/foundry/sap/oauth2-writeback/).
:::

To write back several records in one call, pass an array of objects in `inputs` and list the variables you want in `output`. Use the optional `parallel` block to tune execution. The following example creates two purchase requisitions with `BAPI_PR_CREATE` and returns two output variables:

```json
{
    "function-name": "BAPI_PR_CREATE",
    "commit": true,
    "parallel": { "max-jobs": 2, "max-calls-per-job": 4 },
    "inputs": [
        { "PRHEADER": { "PR_TYPE": "NB" }, "PRITEM": [ { "MATERIAL": "100-100", "PLANT": "1100", "QUANTITY": "1" } ] },
        { "PRHEADER": { "PR_TYPE": "NB" }, "PRITEM": [ { "MATERIAL": "100-200", "PLANT": "1100", "QUANTITY": "2" } ] }
    ],
    "output": ["NUMBER", "PRHEADEREXP"],
    "api-version": 2
}
```

Webhook execution can be parallelized on the SAP side. This happens automatically when `inputs` is an array with more than one object, or when you explicitly supply a `parallel` block, even an empty one. Use the optional `parallel` block to tune execution:

* `max-jobs` — the maximum number of jobs that run at the same time.
* `max-calls-per-job` — the maximum number of records each job handles.

Omitted settings use values defined in the SAP add-on, which default to 3 jobs and 4 calls per job.

Setting `max-jobs` higher than the number of records is harmless: the surplus jobs go unused, and no resources are wasted.

### Response

For a single record without a `parallel` block, the response depends on how many output variables you requested.

A single record with one output variable returns a list of that variable's rows:

```json
[
    { "NUMBER": "0010048439" }
]
```

A single record with multiple output variables returns an object keyed by variable name. Index into it by name, for example `output["NUMBER"]`:

```json
{
    "NUMBER": [ { "NUMBER": "0010048439" } ],
    "PRHEADEREXP": [ { "PREQ_NO": "0010048439", "PR_TYPE": "NB" } ]
}
```

A parallel writeback returns an array with one element per input record, even if there is only one input. For example:

```json
[
    {
        "OUTPUT": { "NUMBER": [ { "NUMBER": "0010048439" } ], "PRHEADEREXP": [ { "PREQ_NO": "0010048439" } ] },
        "ROWNO": 1,
        "MSG": [ { "MSGTYP": "S", "MSGTXT": "Purchase requisition 0010048439 created" } ]
    }
]
```

* `OUTPUT` is that record's result, in the same form as a single-record response.
* `ROWNO` is the position (starting at 1) of the matching entry in your `inputs` array, so you can map each result back to its input.
* `MSG` is the SAP message log for that record. Each message has a type (`MSGTYP`: `S` for success, `E` for error, `W` for warning, `I` for information, or `A` for abort) and text (`MSGTXT`). Because each record reports its own messages, you can see which records succeeded and which failed.

An unsuccessful HTTP response causes the webhook to return an error. A successful webhook response can still contain SAP business errors. Request and inspect the SAP `RETURN` output where available, and check per-record `MSG` entries to determine whether the requested changes succeeded.

### SAP add-on compatibility

Set `api-version` to `2` to use multiple output variables and bulk and parallel writeback. Version `2` requires SAP add-on 2.29.0 or later. If you omit `api-version`, the webhook uses version `1`, which supports a single input and a single output variable, without a `parallel` block.

When switching to version `2`, remove any `retries-per-request` setting greater than `0`.

## Related documentation

The following guides cover workflows that involve both SAP-side and Foundry-side configuration:

* [Extract long text from SAP](/docs/foundry/sap/extract-long-text/): Decompress and ingest long texts from the `STXL` table.
* [Configure custom authorizations and role management](/docs/foundry/sap/configure-custom-authorizations/): Set up custom authorization roles for the SAP add-on.
* [Configure extractors](/docs/foundry/sap/configure-extractors/): Configure SAP BW Business Content extractors.
* [Ingest HANA views from SAP](/docs/foundry/sap/ingest-hana-views/): Publish and ingest HANA external views.
* [User-attributed SAP writeback with OAuth 2.0](/docs/foundry/sap/oauth2-writeback/): Configure OAuth 2.0 for named-user writeback to SAP.
