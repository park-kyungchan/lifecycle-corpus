---
title: "Documentation | Pipeline Builder Expressions > Factorial"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/factorialV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Factorial

> Supported in: Batch, Faster, Streaming

Returns the factorial of an integer from 0 to 20, and null for any other integer.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Integer to take the factorial of.<br>*Expression\<Byte | Integer | Short>*

**Output type:** *Long*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 5 | 120 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
