---
title: "Documentation | Pipeline Builder Expressions > Subtract numbers"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/subtractV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Subtract numbers

> Supported in: Batch, Faster, Streaming

Subtract one number from another number.

**Expression categories:** Numeric

## Declared arguments

* **Left:** Left number.<br>*Expression\<Numeric>*
* **Right:** Right number.<br>*Expression\<Numeric>*

**Output type:** *Numeric*

## Examples

### Example 1: Base case

**Argument values:**

* **Left:** `col_a`
* **Right:** `col_b`

| col\_a | col\_b | **Output** |
| ----- | ----- | ----- |
| 32 | 4 | 28 |
| -5 | -3 | -2 |

***
