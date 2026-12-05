---
title: "Documentation | Pipeline Builder Expressions > Distinct count"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/distinctCountV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Distinct count

> Supported in: Batch, Faster, Streaming

Calculate distinct number of values in column.

**Expression categories:** Aggregate

## Declared arguments

* **Expression:** The column of on which distinct count is computed.<br>*Expression\<ComparableType>*

**Output type:** *Long*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| 2 |
| 4 |
| 3 |

**Outputs:** 3

***

### Example 2: Null case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| 2 |
| 2 |
| *null* |

**Outputs:** 1

***
