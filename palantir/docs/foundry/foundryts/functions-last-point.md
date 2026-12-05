---
title: "Documentation | API Reference > functions.last_point"
source_url: "https://www.palantir.com/docs/foundry/foundryts/functions-last-point/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# foundryts.functions.last\_point

## foundryts.functions.last\_point()

Returns a function that extracts the latest point for a single time series.

The returned point is the last occurring point within the range of a given time series.
Returns an empty summary when the series is empty.

* **Returns:**
  A function that accepts a single time series and returns the last point in the provided series. The dataframe
  contains a single row with the last point.
* **Return type:**
  ([FunctionNode](/docs/foundry/foundryts/nodes-function-node/#foundryts.nodes.FunctionNode)) -> SummarizerNode

## Dataframe schema

| Column name   | Type              | Description            |
|---------------|-------------------|------------------------|
| timestamp     | pandas.Timestamp  | Timestamp of the point |
| value         | Union\[float, str] | Value of the point     |

:::callout{theme="success" title="See Also"}
[`time_extent()`](/docs/foundry/foundryts/functions-time-extent/#foundryts.functions.time_extent), [`first_point()`](/docs/foundry/foundryts/functions-first-point/#foundryts.functions.first_point)
:::

## Examples

```pycon
>>> series = F.points(
...     (1, 0.0),
...     (101, 10.2),
...     (200, 11.3),
...     (123450, 11.8),
... )
>>> series.to_pandas()
                      timestamp  value
0 1970-01-01 00:00:00.000000001    0.0
1 1970-01-01 00:00:00.000000101   10.2
2 1970-01-01 00:00:00.000000200   11.3
3 1970-01-01 00:00:00.000123450   11.8
```

```pycon
>>> lp = F.last_point()(series)
>>> lp.to_pandas()
                      timestamp  value
0 1970-01-01 00:00:00.000123450   11.8
```
