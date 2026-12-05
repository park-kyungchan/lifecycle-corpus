---
title: "Documentation | Pipeline Builder Expressions > Exponential minus one"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/exponentialMinusOneV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Exponential minus one

> Supported in: Batch, Faster, Streaming

Calculates e^x - 1, more accurately than subtracting one from the exponential for values near zero.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Exponent value.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 1.0 | 1.718281828459045 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
