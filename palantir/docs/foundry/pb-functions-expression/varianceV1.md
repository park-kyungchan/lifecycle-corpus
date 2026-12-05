---
title: "Documentation | Pipeline Builder Expressions > Variance"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/varianceV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Variance

> Supported in: Batch, Faster, Streaming

Calculate population variance of values in column.

**Expression categories:** Aggregate

## Declared arguments

* **Expression:** The column of on which variance is computed.<br>*Expression\<Numeric>*

**Output type:** *Double*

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

**Outputs:** 0.66666666667

***

### Example 2: Null case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| 2 |
| *null* |
| 3 |

**Outputs:** 0.25

***
