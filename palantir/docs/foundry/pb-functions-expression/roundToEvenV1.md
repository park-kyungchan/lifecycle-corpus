---
title: "Documentation | Pipeline Builder Expressions > Round to even"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/roundToEvenV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Round to even

> Supported in: Batch, Faster, Streaming

Rounds a number to the nearest integer as a double, rounding halfway cases to the even integer. Keeps the sign of a zero result.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Number to round.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 2.7 | 3.0 |
| 2.5 | 2.0 |
| 3.5 | 4.0 |
| -2.5 | -2.0 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
