---
title: "Documentation | Iceberg storage architecture & settings > Format versions"
source_url: "https://www.palantir.com/docs/foundry/iceberg/versions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Iceberg format version support

The [Apache Iceberg table format specification ↗](https://iceberg.apache.org/spec/) is versioned, with each version extending the previous, though not all tools and clients may support the latest versions.

Foundry supports reading and writing Iceberg tables in format versions 2 and 3.

## Format version defaults

The format version used by default depends on whether [client-side Iceberg table encryption](/docs/foundry/iceberg/storage/#encryption-settings) is enabled.

Foundry defaults to v2 for tables where client-side encryption is disabled, due to limited client support for the v3 specification.

Foundry defaults to v3 for tables where client-side encryption is enabled, as [Iceberg table encryption ↗](https://iceberg.apache.org/docs/nightly/encryption/) is a v3 feature.

## Override format versions

You can optionally override the default format version by specifying the version explicitly using the `format-version` table property.

For example, you can run:

```python tab="PySpark transforms"
@transform.spark.using(
    output=TableOutput("/path/table_name"),
)
def compute(ctx: TransformContext, output: TableTransformOutput) -> None:

    df_custom = ctx.spark_session.createDataFrame([["Hello"], ["World"]], schema=["phrase"])

    df_custom.writeTo(output.identifier)\
    .using("iceberg") \
    .tableProperty("format-version", "3") \
    .createOrReplace()
```

```sql tab="SQL maintenance"
-- Run this statement as a Custom SQL task on the table's Maintenance tab
ALTER TABLE `ri.tables.main.table.00000002...`
SET TBLPROPERTIES ('format-version' = '3')
```

```python tab="External client (PyIceberg)" 
catalog.create_table(
    "path.table",
    schema=schema,
    properties={"format-version": "3"}
)
```

:::callout{theme="danger"}
While you can upgrade tables from v2 to v3, you cannot downgrade v3 tables to v2.
:::

## Column type support

The following Iceberg v2 column types are not supported in Foundry:

* `time`

The following Iceberg v3 column types are not supported in Foundry:

* `geography`
* `geometry`
* `time`
* `timestamp_ns`
* `timestamptz_ns`
* `unknown`
* `variant`

Convert these columns to supported types before using them in Foundry. For example, for nanosecond timestamps, convert to microsecond precision by mapping `timestamp_ns` to `timestamp` and `timestamptz_ns` to `timestamptz`.
