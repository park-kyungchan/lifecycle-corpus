---
title: "Documentation | Pipeline Builder Expressions > Logarithm of one plus"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/logOnePlusV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Logarithm of one plus

> Supported in: Batch, Faster, Streaming

Calculates the natural logarithm of one plus a number, ln(1 + x), more accurately than logarithm for values near zero. Returns null for values less than or equal to -1.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Number to add one to before taking the natural logarithm.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 1.0 | 0.6931471805599453 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
