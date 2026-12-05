---
title: "Documentation | SAP > SAP SLT"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/sap-slt/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SAP SLT

The SAP SLT connector allows you to connect Foundry to SAP systems via an SAP Landscape Transformation (SLT) Replication Server. Data is replicated from source SAP ERP systems to corresponding Operational Delta Queues (ODQ) in the SLT system based on database triggers. The SAP SLT connector enables Foundry to interact with:

* SLT Replication Server tables replicated from source ERP systems
* Local tables within the SLT Replication Server system

:::callout{theme="warning"}
Using the SAP SLT source requires the installation of the [Palantir Foundry Connector 2.0 for SAP Applications add-on](/docs/foundry/sap/overview/) on the SAP SLT Replication Server. Learn more about [connecting via SLT](/docs/foundry/sap/architecture/#connecting-to-an-sap-erp-system-via-an-sap-slt-replication-server).
:::

## Supported capabilities

| Capability | Status |
|------------|--------|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| Streaming syncs | 🟡 Beta |
| [Use in code repositories](/docs/foundry/data-connection/external-transforms/) | 🟢 Generally available |

## Setup

1. Open the [Data Connection](/docs/foundry/data-connection/overview/) application and select **+ New Source** in the upper right corner of the screen.
2. Select **SAP SLT** from the available connector types.
3. Follow the additional configuration prompts to continue the setup of your connector using the information in the sections below. The source is configured to run on a [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker). For existing [agent worker](/docs/foundry/data-connection/core-concepts/#agent-worker) sources, see the [agent worker configuration reference](/docs/foundry/data-connection/agent-worker/).

Learn more about [setting up a connector](/docs/foundry/data-connection/set-up-source/) in Foundry.

### Remote context

The SAP SLT connector requires a **Remote context** value to uniquely identify the RFC connection between the SLT Replication Server and the source ERP system. Use the format `SLT~<Alias_Name>`, where `<Alias_Name>` is the alias name configured in the SAP SLT `LTRC` transaction. Learn more about configuring this in the [SLT configuration guide](/docs/foundry/sap/configure-sap-slt/#slt-configuration) and about [SLT connections](/docs/foundry/sap/architecture/#connecting-to-an-sap-erp-system-via-an-sap-slt-replication-server).

## Authentication

The SAP SLT connector supports the following authentication methods:

| Authentication method | Description |
|----------------------|-------------|
| **Basic Auth** | Provide the username and password of the technical user created when installing the [Connector](/docs/foundry/sap/install-sap-connector/). |
| **Authentication token** | Provide a token to authenticate. |
| **Custom authentication header** | Provide a custom authentication header. |
| **No authentication** | An option used if authentication is set up on the agent machine via certificates. |

## Networking and connectivity

You must properly configure egress policies (if using a [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker)) or your agent networking (if using an [agent worker](/docs/foundry/data-connection/core-concepts/#agent-worker)) to make sure your SAP SLT system can communicate with Foundry.

:::callout{theme="warning" title="Legacy"}
Agent worker is in the [legacy](/docs/foundry/platform-overview/development-life-cycle/) phase of development. We recommend using Foundry worker connections for new sources. See [Foundry worker vs agent worker](/docs/foundry/data-connection/foundry-worker-vs-agent-worker/).
:::

Many SAP systems use custom-signed certificates which can cause SSL handshake exceptions when configuring the connection for the first time. Make sure you have the correct custom certificates from your system and [add them to the source](/docs/foundry/data-connection/set-up-source/#optional-add-certificates) (if using a Foundry worker) or [to the agent directly](/docs/foundry/data-connection/agent-worker/#certificates) (if using an agent worker).

### SAP Data Accelerator

To reach this SAP system through [SAP Data Accelerator](/docs/foundry/sap/data-accelerator/) (SAP's managed connectivity service for systems exposed through an SAP Cloud Connector), set the source's **host** and **port** to your Cloud Connector virtual host and port. Then, assign the client certificate provided by Palantir, allow egress to the SAP Data Accelerator control plane and data plane, and add the **SAP Data Accelerator** property with your control plane URL. This path requires using a [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker).

## Sync data from SAP SLT

Use the [exploration view](/docs/foundry/data-connection/source-exploration/) to create syncs for SAP SLT tables. From the source overview page, select **+ New** next to batch sync, then choose your desired object type from the dropdown:

* **SLT Replication Server:** Data from a source system is replicated via the SLT Replication Server using database triggers on the source ERP system.
* **Local table:** Data is read directly from a table within the SLT Replication Server system itself.

### Sync parameters

For batch syncs, the following settings appear under **Advanced settings**. Some are also configurable at the source level.

| Setting | Description |
|---------|-------------|
| **Max file size** | Maximum size of each output Parquet file. Defaults to 50,000 rows per file. |
| **Clean field names for Avro** | Sanitizes field names so they conform to the [Avro ↗](https://avro.apache.org/) schema rules used by Foundry streams. Required if the dataset will be used in a streaming pipeline. |
| **Ignore unexpected values** | When enabled, date or number values that fail to parse are written as `null` and a summary of parse exceptions is logged at the end of the sync. |
| **Convert dates to strings** | Ingests date fields as strings. Useful when SAP date fields contain unparseable values that hold a special meaning and need to be handled downstream. |
| **Page size** | Rows returned per page when retrieving data from SAP. Defaults to 50,000. Minimum 5,000. |
| **Parallel paging threads** | Number of SAP work processes used to generate page data. Applies to legacy ODP syncs only; not applied to OData syncs. |
| **Plugin worker threads** | Number of Data Connection agent threads used to retrieve page data. |
| **Remote context** | RFC connection identifier to the source system. If set, the initial load bypasses the SLT Replication Server queue and consumes data over RFC instead. Not applicable to OData syncs. |
| **Serialization engine** | Serialization method used for data transfer. |
| **Retries and timeouts** | Retry count, retry delay, and request timeouts. |
| **Resource checks** | Memory and CPU checks during extraction. Disabling can put excess load on the SAP system. |
| **Debug settings** | Trace logging and debug logging. Debug logging starts a background process in SAP — use with caution. |

For incremental batch syncs, the **Max rows per sync** setting bounds the approximate number of rows returned per run. Use it to split the initial sync of a large table into a series of smaller, more resilient runs if intermittent issues (such as network failures) disrupt long-running syncs.

### API version

SAP SLT replication syncs extract data through one of two APIs. Select the API in the **API version** card of the batch or streaming sync editor.

| API | Description |
|-----|-------------|
| **OData** | Uses SAP's [ODP-based data extraction via OData ↗](https://help.sap.com/docs/SAP_NETWEAVER_750/ccc9cdbdc6cd4eceaf1e5485b1bf8f4b/11853413cf124dde91925284133c007d.html). Allows one active subscription per table for the SAP user that the source authenticates as. Does not include remote context or parallel paging. New syncs default to OData when the add-on supports it. |
| **ODP** | Uses SAP's ODP Data Replication API over RFC (ODP-RFC). Allows multiple subscriptions per table, enabling different syncs to ingest the same table independently. Includes remote context and parallel paging. SAP is restricting access to this API. |

:::callout{theme="warning"}
SAP is restricting access to the ODP-RFC API, as described in [SAP Note 3255746 ↗](https://me.sap.com/notes/3255746). SLT syncs that use the **ODP** API will fail once SAP's security patch, which rejects unauthorized ODP-RFC calls, is applied to your SAP system. Migrate these syncs to **OData**.
:::

The OData API requires SAP add-on version 2.34 (SP34) or later with the `PALODATA` component [installed on the SLT system](/docs/foundry/sap/install-sap/#slt-installation), and SAP\_BASIS 7.50 SP09 or later. We recommend SP39 Fix Pack 4 or later. Learn more about the [prerequisites and configuration](/docs/foundry/sap/configure-sap-slt/#use-odp-via-odata-connector-version-234-sp34-and-above).

Follow [Use OData for SAP SLT syncs](/docs/foundry/sap/migrate-slt-to-odata/) to:

* Create new syncs with OData.
* Migrate existing batch and streaming syncs from ODP to OData while keeping their output datasets.

![Sync settings showing the API version selector with OData and ODP options.](/docs/resources/foundry/available-connectors/sap-slt-api-version.png)

#### Reset queue registration

When using the OData API, the first sync configured for a table claims the active subscription for the source's SAP user. **Reset queue registration** resets the current sync's own subscription. It cannot take over a subscription held by another sync; in that case, the run fails with `You cannot reset this sync, an active sync is already configured for this table`. To resolve a conflict with another sync, coordinate termination of that subscription with your SAP Basis team or use a different SAP user. Learn more about [subscription conflicts](/docs/foundry/sap/migrate-slt-to-odata/#subscription-conflicts).

For batch syncs, use **Reset incremental state** rather than this setting to reload a table. For streaming syncs, use [Force snapshot](#force-snapshot).

:::callout{theme="warning"}
Enabling reset queue registration triggers a full reload every time a batch sync runs. On a streaming sync, it is sent with every polling request and can re-initialize the stream repeatedly while it runs. Keep this setting off.
:::

### Streaming syncs

The SAP SLT connector supports streaming syncs for real-time data replication. To create a streaming sync, select **+ New** next to **Streaming sync** from the source overview page. Streaming syncs use the same [API version](#api-version) setting as batch syncs. Keep [Reset queue registration](#reset-queue-registration) off for streaming syncs.

#### Force snapshot

The **Force snapshot** toggle controls whether the stream starts by reading the full table before polling for incremental updates. The setting applies each time the stream starts. Enable this setting when:

* The database trigger on the source ERP system has been reset or corrupted.
* The pointer in the SLT Replication Server has been lost.
* You are [migrating an existing stream from ODP to OData](/docs/foundry/sap/migrate-slt-to-odata/#migrate-an-existing-streaming-sync-from-odp-to-odata).

After the full table has been streamed to Foundry, disable this setting and save so that subsequent streaming only polls for updates.
