---
title: "Documentation | Pipeline Builder Expressions > Square root"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/sqrtV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Square root

> Supported in: Batch, Faster, Streaming

Calculates the square root of a column.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Expression to calculate square root of.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** 9.0

**Output:** 3.0

***

### Example 2: Base case

**Argument values:**

* **Expression:** 16.3216

**Output:** 4.04

***

### Example 3: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
