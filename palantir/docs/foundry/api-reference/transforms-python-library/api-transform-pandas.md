---
title: "Documentation | transforms.api > transform_pandas"
source_url: "https://www.palantir.com/docs/foundry/api-reference/transforms-python-library/api-transform-pandas/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# transforms.api.transform\_pandas

## transforms.api.transform\_pandas(output, \*\*inputs) {#transforms.api.transform\_pandas}

Register the wrapped compute function as a pandas transform.

:::callout{theme="neutral"}
To use the pandas library, you must add `pandas` as a **run** dependency in your `meta.yml` file. For more information, refer to the [documentation ↗](/docs/foundry/transforms-python/project-structure/#metayaml).
:::

:::callout{theme="success"}
If you prefer using Polars DataFrames, use the [`transform_polars`](/docs/foundry/api-reference/transforms-python-library/api-transform-polars/#transforms.api.transform_polars) decorator to register your compute function as a Polars transform.
:::

The `transform_pandas` decorator is used to construct a [`Transform`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform) object from a compute function that accepts and returns [`pandas.DataFrame` ↗](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame) objects. This decorator is similar to the [`transform_df()`](/docs/foundry/api-reference/transforms-python-library/api-transform-df/#transforms.api.transform_df) decorator, however the [`pyspark.sql.DataFrame` ↗](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.html#pyspark.sql.DataFrame) objects are converted to [`pandas.DataFrame` ↗](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame) objects before the computation, and converted back afterwards.

```python
>>> @transform_pandas(
...     Output('/path/to/output/dataset'),  # An unnamed Output spec
...     first_input=Input('/path/to/first/input/dataset'),
...     second_input=Input('/path/to/second/input/dataset'),
... )
... def my_compute_function(first_input, second_input):
...     # type: (pandas.DataFrame, pandas.DataFrame) -> pandas.DataFrame
...     return first_input.concat(second_input)
```

:::callout{theme="success"}
You can wrap a pandas transform with the [`incremental`](/docs/foundry/api-reference/transforms-python-library/api-incremental/#transforms.api.incremental) decorator to run it incrementally. When `@incremental` wraps `transform_pandas`, inputs are read using the `added` mode and the write mode is determined by `@incremental`. If you need to read or write using non-default modes, use the [`transform()`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.transform) decorator instead.
:::

```python
>>> @incremental()
... @transform_pandas(
...     Output('/path/to/output/dataset'),
...     first_input=Input('/path/to/first/input/dataset'),
... )
... def compute(first_input):
...     # type: (pandas.DataFrame) -> pandas.DataFrame
...     # "added" rows are provided; output write behavior is controlled by @incremental
...     return first_input
```

Note that `transform_pandas` should only be used on datasets that can fit into memory. If you have larger datasets that you wish to filter down before converting to pandas you should write your transformation using the [`transform_df()`](/docs/foundry/api-reference/transforms-python-library/api-transform-df/#transforms.api.transform_df) decorator and the [`pyspark.sql.SparkSession.createDataFrame()` ↗](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.SparkSession.createDataFrame.html#pyspark.sql.SparkSession.createDataFrame) method.

```python
>>> @transform_df(
...     Output('/path/to/output/dataset'),  # An unnamed Output spec
...     first_input=Input('/path/to/first/input/dataset'),
...     second_input=Input('/path/to/second/input/dataset'),
... )
... def my_compute_function(ctx, first_input, second_input):
...     # type: (pyspark.sql.DataFrame, pyspark.sql.DataFrame) -> pyspark.sql.DataFrame
...     pd = first_input.filter(first_input.county == 'UK').toPandas()
...     # Perform pandas operations on a subset of the data before converting back to a PySpark DataFrame
...     return ctx.spark_session.createDataFrame(pd)
```

* **Parameters:**
  * **output** ([*Output*](/docs/foundry/api-reference/transforms-python-library/api-output/#transforms.api.Output)) – The single [`Output`](/docs/foundry/api-reference/transforms-python-library/api-output/#transforms.api.Output) spec for the transform.
  * **\*\*inputs** ([*Input*](/docs/foundry/api-reference/transforms-python-library/api-input/#transforms.api.Input)) – `kwargs` comprised of named [`Input`](/docs/foundry/api-reference/transforms-python-library/api-input/#transforms.api.Input) specs.
