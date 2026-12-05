---
title: "Documentation | Pipeline Builder Expressions > Arcsinh"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/arcsinhV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Arcsinh

> Supported in: Faster, Streaming

Inverse hyperbolic sine function.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** The value to compute arcsinh on.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 0.0 | 0.0 |
| 0.5 | 0.48121182505960347 |
| 1.0 | 0.881373587019543 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
