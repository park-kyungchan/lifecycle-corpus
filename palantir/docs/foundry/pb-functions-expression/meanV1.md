---
title: "Documentation | Pipeline Builder Expressions > Mean"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/meanV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Mean

> Supported in: Batch, Faster, Streaming

Calculate mean of values in column.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** The column of on which mean is computed.<br>*Expression\<Numeric>*

**Output type:** *Decimal | Double*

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

**Outputs:** 3.0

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

**Outputs:** 2.5

***
