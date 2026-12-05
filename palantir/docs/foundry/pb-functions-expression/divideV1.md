---
title: "Documentation | Pipeline Builder Expressions > Divide numbers"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/divideV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Divide numbers

> Supported in: Batch, Faster, Streaming

Divide one number by another number.

**Expression categories:** Numeric

## Declared arguments

* **Left:** Numerator.<br>*Expression\<Numeric>*
* **Right:** Denominator.<br>*Expression\<Numeric>*

**Output type:** *Decimal | Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Left:** `col_a`
* **Right:** `col_b`

| col\_a | col\_b | **Output** |
| ----- | ----- | ----- |
| 4 | 2 | 2.0 |
| 11 | 2 | 5.5 |

***
