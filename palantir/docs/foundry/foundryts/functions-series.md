---
title: "Documentation | API Reference > functions.series"
source_url: "https://www.palantir.com/docs/foundry/foundryts/functions-series/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# foundryts.functions.series

## foundryts.functions.series(\*args)

Creates a reference to all input time series that operations can be applied on.

Each input time series ID is translated to an element in a `NodeCollection` where each element
is just a reference to the existing time series in the Foundry ecosystem.

* **Parameters:**
  **\*args** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – Args for all time series IDs to use for creating time series references in the `NodeCollection`.
* **Returns:**
  A [`NodeCollection`](/docs/foundry/foundryts/node-collection/#foundryts.NodeCollection) of all the time series IDs passed.
* **Return type:**
  [NodeCollection](/docs/foundry/foundryts/node-collection/#foundryts.NodeCollection)

## Dataframe schema

| Column name   | Type              | Description            |
|---------------|-------------------|------------------------|
| series        | str               | Time series ID         |
| timestamp     | pandas.Timestamp  | Timestamp of the point |
| value         | Union\[float, str] | Value of the point     |

:::callout{theme="success" title="See Also"}
[`points()`](/docs/foundry/foundryts/functions-points/#foundryts.functions.points)
:::

## Examples

```pycon
>>> altimeter_series = F.series(
...     "altimeter_aircraft-1",
...     "altimeter_aircraft-2",
... )
>>> altimeter_series.to_pandas()
                   series               timestamp     value
0    altimeter_aircraft-1 2024-09-06 07:00:00.000 -1.185493
1    altimeter_aircraft-1 2024-09-06 07:01:30.983  0.830117
2    altimeter_aircraft-1 2024-09-06 07:03:01.966  0.115240
3    altimeter_aircraft-1 2024-09-06 07:04:32.949  0.059973
4    altimeter_aircraft-1 2024-09-06 07:06:03.932 -0.290032
..                    ...                     ...       ...
495  altimeter_aircraft-2 2024-09-06 19:30:36.585  1.204543
496  altimeter_aircraft-2 2024-09-06 19:32:07.568 -1.183036
497  altimeter_aircraft-2 2024-09-06 19:33:38.551  0.216189
498  altimeter_aircraft-2 2024-09-06 19:35:09.534 -0.854239
499  altimeter_aircraft-2 2024-09-06 19:36:40.517  0.312806
```
