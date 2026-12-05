---
title: "Documentation | Pipeline Builder Expressions > Product"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/productV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Product

> Supported in: Batch

Calculates the product of all input columns.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** *no description*<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `factor`

**Given input table:**

| factor |
| ----- |
| 2 |
| 4 |
| 3 |

**Outputs:** 24.0

***

### Example 2: Base case

**Argument values:**

* **Expression:** `factor`

**Given input table:**

| factor |
| ----- |
| 2 |
| *null* |
| 3 |

**Outputs:** 6.0

***
