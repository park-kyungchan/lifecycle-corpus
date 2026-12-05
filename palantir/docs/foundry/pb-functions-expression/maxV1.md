---
title: "Documentation | Pipeline Builder Expressions > Max"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/maxV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Max

> Supported in: Batch, Faster, Streaming

Calculate maximum value in column.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** The column of on which max is computed.<br>*Expression\<ComparableType>*

**Output type:** *ComparableType*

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

**Outputs:** 4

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

**Outputs:** 3

***
