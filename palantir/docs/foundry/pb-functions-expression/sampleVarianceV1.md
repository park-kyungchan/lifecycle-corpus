---
title: "Documentation | Pipeline Builder Expressions > Sample variance"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/sampleVarianceV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Sample variance

> Supported in: Batch, Faster, Streaming

Calculate the sample variance of values in column.

**Expression categories:** Aggregate

## Declared arguments

* **Expression:** Calculate the sample variance of this expression.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| 2 |
| 2 |
| 3 |

**Outputs:** 0.33333333333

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

**Outputs:** 0.5

***
