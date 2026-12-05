---
title: "Documentation | Pipeline Builder Expressions > Sign"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/signV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Sign

> Supported in: Batch, Faster, Streaming

Returns -1.0 for a negative number, 1.0 for a positive number, and the number itself for zero or not a number.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Number to take the sign of.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 2.5 | 1.0 |
| -0.1 | -1.0 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
