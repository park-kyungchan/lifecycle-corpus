---
title: "Documentation | Available connectors > Lakehouse Iceberg REST catalog"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/lakehouse-iceberg-rest-catalog/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Lakehouse Iceberg REST catalog

Connect Foundry to Google Cloud Lakehouse through the [Google Cloud Storage](/docs/foundry/available-connectors/google-cloud-storage/) connector. Lakehouse is configured as an Iceberg catalog on a Google Cloud Storage source. The registered virtual tables use Iceberg format and point to tables in that Lakehouse catalog.

## Supported capabilities

| Capability | Status |
| --- | --- |
| [Virtual tables](/docs/foundry/data-integration/virtual-tables/) | 🟢 Generally available |
| Manual registration | 🟢 Generally available |
| Automatic registration | 🟢 Generally available |
| Table inputs | 🟢 Generally available: [Iceberg ↗](https://iceberg.apache.org/) in [Code Repositories](/docs/foundry/code-repositories/overview/), [Pipeline Builder](/docs/foundry/pipeline-builder/overview/) |
| Table outputs | 🟢 Generally available: [Iceberg ↗](https://iceberg.apache.org/) in [Code Repositories](/docs/foundry/code-repositories/overview/), [Pipeline Builder](/docs/foundry/pipeline-builder/overview/) |
| Incremental pipelines | 🟢 Generally available: `APPEND` only |
| Compute pushdown | 🔴 Not available |

## Setup

Lakehouse catalog setup is part of the Google Cloud Storage connector configuration. To configure Lakehouse, add the `Catalog` setting on a Google Cloud Storage source, then select **Lakehouse Catalog**.

:::callout{theme="neutral"}
You cannot use the same Google Cloud Storage source for both a Lakehouse catalog and bring-your-own-bucket (BYOB) Iceberg storage. Create a separate source for each workflow. Configure the Lakehouse source with **Catalog** set to **Lakehouse Catalog**, and configure the BYOB source without a **Catalog** setting.
:::

See the [Google Cloud Storage Lakehouse catalog setup](/docs/foundry/available-connectors/google-cloud-storage/#lakehouse-catalog) instructions for authentication, networking, and source configuration details.

## Register virtual tables

To register a table from Lakehouse, open the configured Google Cloud Storage source and register a virtual table with **Format** set to **Iceberg**. See the [Google Cloud Storage registration instructions](/docs/foundry/available-connectors/google-cloud-storage/#register-lakehouse-iceberg-virtual-tables) for the full workflow.
