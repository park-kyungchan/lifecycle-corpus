---
title: "Documentation | Pipeline Builder Expressions > Add numbers"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/addV2/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Add numbers

> Supported in: Batch, Faster, Streaming

Calculates the sum of all input columns.

**Expression categories:** Numeric

## Declared arguments

* **Expressions:** List of columns to be added.<br>*List\<Expression\<Numeric>>*

**Output type:** *Numeric*

## Examples

### Example 1: Base case

**Argument values:**

* **Expressions:** \[`col_a`, `col_b`]

| col\_a | col\_b | **Output** |
| ----- | ----- | ----- |
| 0 | 1 | 1 |
| 3 | -2 | 1 |

***
