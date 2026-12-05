---
title: "Documentation | Pipeline Builder Expressions > Hypotenuse"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/hypotenuseV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Hypotenuse

> Supported in: Batch, Faster, Streaming

Returns sqrt(x² + y²) without intermediate overflow or underflow. Returns infinity if either number is infinite, even if the other is not a number.

**Expression categories:** Numeric

## Declared arguments

* **X:** First side of the right triangle.<br>*Expression\<Numeric>*
* **Y:** Second side of the right triangle.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **X:** `x`
* **Y:** `y`

| x | y | **Output** |
| ----- | ----- | ----- |
| 3.0 | 4.0 | 5.0 |
| -5.0 | 12.0 | 13.0 |
| 1.0 | 1.0 | 1.4142135623730951 |

***

### Example 2: Null case

**Description:** Returns null if either number is null.

**Argument values:**

* **X:** `x`
* **Y:** `y`

| x | y | **Output** |
| ----- | ----- | ----- |
| *null* | 1.0 | *null* |
| 1.0 | *null* | *null* |
| *null* | Infinity | *null* |

***
