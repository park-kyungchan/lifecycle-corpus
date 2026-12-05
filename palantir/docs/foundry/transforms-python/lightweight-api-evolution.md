---
title: "Documentation | Libraries > Single-node API evolution"
source_url: "https://www.palantir.com/docs/foundry/transforms-python/lightweight-api-evolution/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Single-node transforms API evolution

The transforms API for [single-node compute](/docs/foundry/transforms-python/compute-engines/) has evolved over time to support more streamlined syntax options.

Reference this page for details on the evolution of the single-node API.

To start writing single-node transforms, see [Getting started](/docs/foundry/transforms-python/getting-started/) or the Polars and pandas examples in [Transforms](/docs/foundry/transforms-python/transforms/#define-transforms). These pages explain how to use single-node transforms as the default compute option.

## Legacy syntax: @lightweight decorator

The original syntax for single-node compute is the `@lightweight` decorator. This syntax option remains fully supported.

```python
from transforms.api import transform, lightweight, Input, Output


@lightweight
@transform(
    output=Output("/path/data/output"),
    input=Input("/path/data/input"),
)
def clean(output, input):
    df = input.polars()
    output.write_table(df)
```

## Updated syntax for single-node

The new recommended syntax for accessing single-node transforms is `@transform.using`. This API removes the need for additional lightweight imports and streamlines the creation of single-node transforms as the default.

The new API is available from transforms version 3.68.0 and higher. To make this available in Code Repositories, upgrade your repository with the [repository upgrade guide](/docs/foundry/code-repositories/repository-upgrades/). Ensure that the `transformsLangPythonPluginVersion` is equal to 1.978.0 or higher.

To learn more about transforms versions, see the [transforms versions overview](/docs/foundry/transforms-common/transforms-versions/).

```python
from transforms.api import transform, Input, Output


@transform.using(
    output=Output("/path/data/output"),
    input=Input("/path/data/input"),
)
def clean(output, input):
    df = input.polars()
    output.write_table(df)
```

To summarize, you can create a single-node transform using any of the below syntax options:

* Updated API:<br>`@transform.using(...)`
* Updated API explicitly referencing Lightweight:<br>`@transform.lightweight(...)`
* Legacy API with @lightweight decorator:<br>`@lightweight` <br>`@transform(...)`

## Updated syntax for Spark

Alongside the new, default single-node API, there is a new transforms API for Spark. The recommended syntax is `@transform.spark.using`.

The new API is available from transforms version 3.95.0 and higher. To make this available in Code Repositories, upgrade your repository with the [repository upgrade guide](/docs/foundry/code-repositories/repository-upgrades/). Ensure that the `transformsLangPythonPluginVersion` is equal to 1.1003.0 or higher.

```python
from transforms.api import transform, Input, Output


@transform.spark.using(
    output=Output("/path/data/output"),
    input=Input("/path/data/input"),
)
def clean(output, input):
    df = input.dataframe()
    output.write_dataframe(df)
```

## Updated syntax for Databricks Connect

To define transforms that push down compute to Databricks via Databricks Connect, use the combined decorator `@transform.databricks.using`. This standardized syntax replaces patterns that previously mixed `@databricks` and `@transform` decorators.

You can chain configuration methods to specify compute and dependencies:

* `with_compute(cluster_id="<cluster-id>")` to connect to a specific Databricks compute cluster
* `with_dependencies(dependencies=["<dependency>"])` to install Python packages required by UDFs on Databricks compute

By default, Databricks Connect establishes a session using serverless compute.

```python
from pyspark.sql.functions import col
from transforms.api import transform
from transforms.tables import DatabricksInput, DatabricksOutput, TableInput, TableOutput

@transform.databricks.using(
    source_table=TableInput('/Project/folder/input'),
    output_table=TableOutput(
        '/Project/folder/output',           # Register virtual table in Foundry
        'ri.magritte..source.1234',         # Databricks source connection RID
        'CATALOG.SCHEMA.TABLE',             # Unity Catalog table target in Databricks
    ),
).with_compute(cluster_id="<cluster-id>")
def compute(source_table: DatabricksInput, output_table: DatabricksOutput):
    df = source_table.dataframe()
    df = df.filter(col('id') > 1)
    output_table.write_dataframe(df)
```

For UDFs that require additional Python dependencies, configure them with `with_dependencies`:

```python
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType
from transforms.api import transform
from transforms.tables import DatabricksOutput, TableOutput

@udf(returnType=StringType())
def get_joke():
    from pyjokes import get_joke
    return get_joke()

@transform.databricks.using(
    output_table=TableOutput(
        '/Project/folder/output',
        'ri.magritte..source.1234',
        'CATALOG.SCHEMA.TABLE',
    ),
).with_dependencies(dependencies=["pyjokes<1"])
def compute(output_table: DatabricksOutput):
    df = output_table.spark_session.range(1, 10)
    df = df.withColumn('jokes', get_joke())
    output_table.write_dataframe(df)
```

## Troubleshoot version errors with @transform.using

If you receive an error message similar to the following, you may be on an older version of the transforms library that does not support the updated syntax.

* `Usage of transform.using() on outdated repository`
* `AttributeError: 'function' object has no attribute 'using'`

To resolve this issue, try the following options:

* Upgrade your repository to the latest version of the `transforms` library and repository template following [the repository upgrade guide](/docs/foundry/code-repositories/repository-upgrades/).
* Switch to [legacy syntax](#legacy-syntax-lightweight-decorator).
