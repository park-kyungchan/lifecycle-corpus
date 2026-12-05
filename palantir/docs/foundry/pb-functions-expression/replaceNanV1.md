---
title: "Documentation | Pipeline Builder Expressions > Replace NaN"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/replaceNanV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Replace NaN

> Supported in: Batch, Faster, Streaming

Returns the value unless it is NaN, in which case returns the replacement. Returns a float if the value is a float and the replacement is a float or null, and a double otherwise.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Number to return unless it is NaN.<br>*Expression\<Numeric>*
* **Replacement:** Number to return when the value is NaN.<br>*Expression\<Numeric>*

**Output type:** *Double | Float*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`
* **Replacement:** `replacement`

| value | replacement | **Output** |
| ----- | ----- | ----- |
| 1.5 | 0.0 | 1.5 |
| NaN | 0.0 | 0.0 |

***

### Example 2: Base case

**Description:** Returns a float if both numbers are floats.

**Argument values:**

* **Expression:** `value`
* **Replacement:** `replacement`

| value | replacement | **Output** |
| ----- | ----- | ----- |
| 2.5 | 1.0 | 2.5 |
| -0.0 | 1.0 | -0.0 |

***

### Example 3: Null case

**Description:** Returns null if the value is null, or if it is NaN and the replacement is null.

**Argument values:**

* **Expression:** `value`
* **Replacement:** `replacement`

| value | replacement | **Output** |
| ----- | ----- | ----- |
| *null* | 1.0 | *null* |
| NaN | *null* | *null* |
| 1.5 | *null* | 1.5 |

***
