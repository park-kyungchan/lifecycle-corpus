---
title: "Documentation | Pipeline Builder Expressions > Cube root"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/cubeRootV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Cube root

> Supported in: Batch, Faster, Streaming

Calculates the cube root of a number. The cube root of a negative number is negative.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Number to calculate the cube root of.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 27.0 | 3.0 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
