---
title: "Documentation | Python transforms > Transforms with Iceberg"
source_url: "https://www.palantir.com/docs/foundry/iceberg/python-transform-basics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Transforms with Iceberg

This page provides an introductory guide to working with Iceberg tables in Python transforms, including background on the relevant APIs and syntax. To jump straight to runnable code, see [Code examples](/docs/foundry/iceberg/code-examples/). For incremental logic, see [Incremental Python transforms with Iceberg](/docs/foundry/iceberg/incremental-transforms/).

Just like when working with datasets, [Python transforms](/docs/foundry/transforms-python/transforms/) on Foundry Iceberg tables are composed of three key components:

1. [**Input and output declaration**](#input-and-output-declaration) through the transform decorator
2. [**Runtime object definition**](#runtime-object-definition) through the compute function signature
3. [**Compute logic**](#compute-logic) through the body of your compute function

![A Python transform with its input and output declaration, runtime object definition, and compute logic sections labeled.](/docs/resources/foundry/iceberg/transform-parts-diagram.png)

## Input and output declaration

Foundry provides the following declaration classes as part of the **`transforms.tables`** library for defining Iceberg table inputs and outputs to a transform:

| API & import path | Description | Dataset equivalent |
|---|---|---|
| **`TableInput`** | Declares an Iceberg table as an input inside the transforms decorator. | `Input`<br>(`transforms.api`) |
| **`TableOutput`** | Declares an Iceberg table as an output inside the transforms decorator. | `Output`<br>(`transforms.api`) |

These inputs and outputs are declared inside the transform decorator. Iceberg leverages the same transforms decorators as datasets: `@transform.using` for single-node compute and `@transform.spark.using` for PySpark.

## Runtime object definition

Foundry provides the following runtime objects as part of the **`transforms.tables`** and **`transforms.api`** libraries for reading and writing Iceberg tables in a transform:

| Single-node API | PySpark API | Description | Dataset equivalents |
|---|---|---|---|
| **`IcebergInput`** | **`TableTransformInput`** | Handle to the input table.  | `LightweightInput`, `TransformInput`<br>(`transforms.api`) |
| **`IcebergOutput`** | **`TableTransformOutput`** | Handle to the output table. | `LightweightOutput`, `TransformOutput`<br>(`transforms.api`) |
| **`IncrementalIcebergInput`** | **`IncrementalTableTransformInput`** | Handle to the input table for incremental transforms.  | `IncrementalTransformInput`<br>(`transforms.api`) |
| **`IncrementalIcebergOutput`** | **`TableTransformOutput`** | Handle to the output table for incremental transforms.  | `IncrementalTransformOutput`<br>(`transforms.api`) |

## Compute logic

The body of your compute function is where you read from your inputs, transform the data, and write to your outputs. You can generally do this with standard dataframe code, which is agnostic to whether the runtime objects are Iceberg tables or datasets.

You read the input table into a dataframe, transform it with the dataframe library of your choice, and write the result back. The fact that the underlying table is Iceberg is invisible at this layer: the runtime object performs the Iceberg-aware read and write, and your dataframe library performs the compute in between.

The read and write methods available to you depend on the runtime object you received:

| Runtime compute | Read the input | Write the output |
|---|---|---|
| **Single node**<br>(`IcebergInput`,<br>`IcebergOutput`) | `.polars()` → [Polars LazyFrame ↗](https://docs.pola.rs/api/python/stable/reference/lazyframe/index.html), <br>`.pandas()` → [pandas DataFrame ↗](https://pandas.pydata.org/docs/reference/frame.html), <br>`.arrow()` → [Arrow Table ↗\*](https://arrow.apache.org/docs/python/generated/pyarrow.Table.html) | `.write_table(df)` |
| **PySpark**<br>(`TableTransformInput`,<br>`TableTransformOutput`) | `.dataframe()` → [PySpark DataFrame ↗](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.html) | `.write_dataframe(df)` |

\* Arrow tables are commonly used with the [DuckDB SQL API ↗](https://duckdb.org/docs/current/sql/query_syntax/select).

The above-listed methods are Foundry APIs, which enable you to read from and write to the runtime objects. Once you have read the input, you can use the open-source APIs linked in the table for data transformation, without needing to reference any Foundry-specific implementation.

For example:

```python tab="Polars"
import polars as pl
from transforms.api import transform
from transforms.tables import IcebergInput, IcebergOutput, TableInput, TableOutput


@transform.using(
    source=TableInput("/path/source"),
    output=TableOutput("/path/output"),
)
def compute(source: IcebergInput, output: IcebergOutput):
    df = source.polars()                          # read into a Polars LazyFrame
    df = df.filter(pl.col("status") == "active")  # generic Polars 
    output.write_table(df)                        # write the frame back
```

```python tab="DuckDB"
from transforms.api import transform, LightweightContext
from transforms.tables import IcebergInput, IcebergOutput, TableInput, TableOutput


@transform.using(
    source=TableInput("/path/source"),
    output=TableOutput("/path/output"),
)
def compute(ctx: LightweightContext, source: IcebergInput, output: IcebergOutput):
    conn = ctx.duckdb().conn                      # DuckDB connection from the context
    conn.register("source", source.arrow())       # read into arrow & register with DuckDB
    query = conn.sql(                             # generic DuckDB SQL
        "SELECT * FROM source WHERE status = 'active'"
    )
    output.write_table(query.to_arrow_table())    # write the Arrow table back
```

```python tab="pandas"
import pandas as pd
from transforms.api import transform
from transforms.tables import IcebergInput, IcebergOutput, TableInput, TableOutput


@transform.using(
    source=TableInput("/path/source"),
    output=TableOutput("/path/output"),
)
def compute(source: IcebergInput, output: IcebergOutput):
    df = source.pandas()                          # read into a pandas DataFrame
    df = df[df["status"] == "active"]             # generic pandas 
    output.write_table(df)                        # write the DataFrame back  
```

```python tab="PySpark"
from transforms.api import transform
from transforms.tables import TableInput, TableOutput, TableTransformInput, TableTransformOutput


@transform(
    source=TableInput("/path/source"),
    output=TableOutput("/path/output"),
)
def compute(source: TableTransformInput, output: TableTransformOutput):
    df = source.dataframe()                       # read into a PySpark DataFrame
    df = df.filter(df.status == "active")         # generic PySpark 
    output.write_dataframe(df)                    # write the DataFrame back
```

### Advanced: Accessing the underlying Iceberg tables

For advanced operations and access to underlying [Iceberg Spark ↗](https://iceberg.apache.org/docs/latest/spark-writes/) and [PyIceberg ↗](https://py.iceberg.apache.org/) APIs, you can reach through the runtime object to the underlying open-source objects and identifiers. See the [advanced Iceberg APIs](/docs/foundry/iceberg/advanced-apis/) page for details.
