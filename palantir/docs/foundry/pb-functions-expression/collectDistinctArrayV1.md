---
title: "Documentation | Pipeline Builder Expressions > Collect distinct array"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/collectDistinctArrayV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Collect distinct array

> Supported in: Batch, Faster, Streaming

Collects an array of deduplicated values within each group. Null values are ignored.

**Expression categories:** Aggregate

## Declared arguments

* **Expression:** The column of values to collect into an array, keeping distinct values only.<br>*Expression\<T>*

**Type variable bounds:** *T accepts ComparableType*

**Output type:** *Array\<T>*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `factor`

**Given input table:**

| factor |
| ----- |
| 2 |
| 2 |
| 3 |

**Outputs:** \[ 2, 3 ]

***

### Example 2: Null case

**Argument values:**

* **Expression:** `factor`

**Given input table:**

| factor |
| ----- |
| 2 |
| *null* |
| 3 |

**Outputs:** \[ 2, 3 ]

***
