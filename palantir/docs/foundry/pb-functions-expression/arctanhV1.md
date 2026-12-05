---
title: "Documentation | Pipeline Builder Expressions > Arctanh"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/arctanhV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Arctanh

> Supported in: Batch, Faster, Streaming

Inverse hyperbolic tangent function.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** The value to compute arctanh on.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 0.0 | 0.0 |
| 0.5 | 0.5493061443340548 |
| -0.5 | -0.5493061443340548 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
