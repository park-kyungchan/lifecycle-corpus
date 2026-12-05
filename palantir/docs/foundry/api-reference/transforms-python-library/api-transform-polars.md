---
title: "Documentation | transforms.api > transform_polars"
source_url: "https://www.palantir.com/docs/foundry/api-reference/transforms-python-library/api-transform-polars/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# transforms.api.transform\_polars

## transforms.api.transform\_polars(output, \*\*inputs) {#transforms.api.transform\_polars}

Register the wrapped compute function as a Polars transform.

:::callout{theme="neutral"}
To use the Polars library, you must add `polars` as a **run** dependency in your `meta.yml` file. For more information, refer to the [documentation ↗](/docs/foundry/transforms-python/project-structure/#metayaml). <br><br>
The `transform_polars` decorator is a thin wrapper around the `lightweight` decorator. Using it results in the creation of a lightweight transform that lacks some features of a regular transform. <br><br>
This works similarly to the [`transform_pandas()`](/docs/foundry/api-reference/transforms-python-library/api-transform-pandas/#transforms.api.transform_pandas) decorator, however, instead of pandas DataFrames, the user code is given and is expected to return Polars DataFrames. <br><br>
Note that spark profiles cannot be used with lightweight transforms, meaning that they also cannot be used with `@transform_polars`.

```python
>>> @transform_polars(
...     Output('ri.main.foundry.dataset.out'),  # An unnamed Output spec
...     first_input=Input('ri.main.foundry.dataset.in1'),
...     second_input=Input('ri.main.foundry.dataset.in2'),
... )
... def my_compute_function(ctx, first_input, second_input):
...     # type: (polars.DataFrame, polars.DataFrame) -> polars.DataFrame
...     return first_input.join(second_input, on='id', how="inner")
```
:::

* **Parameters:**
  * **output** ([*Output*](/docs/foundry/api-reference/transforms-python-library/api-output/#transforms.api.Output)) – The single [`Output`](/docs/foundry/api-reference/transforms-python-library/api-output/#transforms.api.Output) spec for the transform.
  * **\*\*inputs** ([*Input*](/docs/foundry/api-reference/transforms-python-library/api-input/#transforms.api.Input)) – `kwargs` comprised of named [`Input`](/docs/foundry/api-reference/transforms-python-library/api-input/#transforms.api.Input) specs.
