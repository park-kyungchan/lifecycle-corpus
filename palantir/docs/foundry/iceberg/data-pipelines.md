---
title: "Documentation | Working with Iceberg in Foundry > Data pipelines"
source_url: "https://www.palantir.com/docs/foundry/iceberg/data-pipelines/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Build data pipelines with Iceberg tables

You can use Foundry Iceberg tables as inputs and outputs in [Python transforms](/docs/foundry/transforms-python/overview/), [Pipeline Builder](/docs/foundry/pipeline-builder/overview/), and [SQL Studio](/docs/foundry/sql-warehousing/sql-studio/). This page provides a high-level overview of the available workflows.

## Choose a pipeline authoring experience

Choose an authoring experience based on how you want to define your pipeline:

* [Python transforms](#build-pipelines-with-python-transforms) for custom transformation code and libraries
* [Pipeline Builder](#build-pipelines-with-pipeline-builder) for a visual workflow
* [SQL Studio](#build-pipelines-with-sql) for SQL queries that create and modify outputs

The following table compares incremental processing and encryption support for each authoring experience:

| Authoring experience | Compute engine | Non-incremental | Append-only incremental | Changelog incremental | Client-side encryption |
|---|---|---:|---:|---:|---:|
| Python transforms | **Spark:** Foundry APIs | ✅ | ✅ | ✅ | ✅ |
| Python transforms | **Spark:** Iceberg Spark APIs | ✅ | ✅ | ✅ | ✅ |
| Python transforms | **Single-node:** Foundry APIs | ✅ | ✅ | ❌ | 🟡 |
| Python transforms | **Single-node:** PyIceberg APIs | ✅ | ✅ | ❌ | ❌ |
| Pipeline Builder | **Standard Spark** pipelines | ✅ | ✅ | ❌ | ✅ |
| Pipeline Builder | **Faster** pipelines | ✅ | ❌ | ❌ | ✅ |
| SQL Studio | **Spark:** Furnace | ✅ | ❌ | ❌ | ✅ |

All Foundry-managed Iceberg tables must use server-side encryption. The final column refers to the [client-side encryption](/docs/foundry/iceberg/storage/#encryption-settings) option and whether the given pipeline type currently supports reading and writing tables with this additional layer of [Iceberg table encryption ↗](https://iceberg.apache.org/docs/latest/encryption/).

Foundry's APIs for single-node Python transforms support reading and writing client-side encrypted Iceberg tables, but filter pushdown is not currently supported in this scenario.

## Build pipelines with Python transforms

Python transforms offer the ability to create Spark or single-node pipelines using a variety of open-source libraries and compute engines.

For details on working with Iceberg in Python transforms, see:

* [Transforms with Iceberg](/docs/foundry/iceberg/python-transform-basics/)
* [Code examples](/docs/foundry/iceberg/code-examples/)
* [Advanced Iceberg APIs](/docs/foundry/iceberg/advanced-apis/)
* [Incremental transforms](/docs/foundry/iceberg/incremental-transforms/)
* [Incremental code examples](/docs/foundry/iceberg/incremental-code-examples/)

## Build pipelines with Pipeline Builder

[Pipeline Builder](/docs/foundry/pipeline-builder/overview/) provides a no-code graphical interface for constructing data pipelines.

You can use Iceberg tables as inputs and outputs in Pipeline Builder:

1. Open Pipeline Builder and create a standard or faster batch pipeline.
2. Select **Add Foundry data**, then select an existing Iceberg table.
3. Add and connect the transforms required for your workflow.
4. In the pipeline outputs panel, select **Add pipeline output**.
5. Select **Foundry Iceberg table**, then configure the output name and location.
6. Preview the result, then deploy the pipeline.

To process an input incrementally, use a standard Spark pipeline and set the Iceberg input's computation mode to **Incremental**.

:::callout{theme="neutral"}
The option to create an Iceberg table as a pipeline output will only appear for pipelines in projects that have Iceberg storage configured. See [Configuring Iceberg settings in Control Panel](/docs/foundry/iceberg/iceberg-settings/) for details.
:::

## Build pipelines with SQL

Use [SQL Studio](/docs/foundry/sql-warehousing/sql-studio/) or [Arrow Flight SQL](/docs/foundry/sql-warehousing/arrow-flight-sql/) to create Iceberg tables with `CREATE TABLE AS SELECT` and modify those tables with `INSERT`, `UPDATE`, `DELETE`, or `MERGE`. See the [SQL dialect](/docs/foundry/sql-warehousing/sql-dialect/) documentation for supported syntax.

Similar to other pipelines, you can create scheduled builds on SQL pipelines. You can choose which SQL statement to run when rebuilding a table by setting the active SQL definition using [SQL definitions](/docs/foundry/sql-warehousing/sql-definitions/). For example, you can set whether to run a `CREATE OR REPLACE...` statement or an `INSERT...` statement on scheduled builds.

See [Create and modify an Iceberg table](/docs/foundry/sql-warehousing/sql-examples/#create-and-modify-an-iceberg-table) for SQL pipelining examples.
