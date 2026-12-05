---
title: "Documentation | Pipeline Builder Expressions > Cotangent"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/cotangentV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Cotangent

> Supported in: Batch, Faster, Streaming

Takes the cotangent of an angle.

**Expression categories:** Numeric

## Declared arguments

* **Angle unit:** Angle unit which is either degrees or radians.<br>*Enum\<Degrees, Radians>*
* **Angle value:** Angle value in either radians or degrees.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Angle unit:** `radians`
* **Angle value:** `angle`

| angle | **Output** |
| ----- | ----- |
| 1.0 | 0.6420926159343306 |
| -1.0 | -0.6420926159343306 |
| 0.5 | 1.830487721712452 |

***

### Example 2: Base case

**Argument values:**

* **Angle unit:** `degrees`
* **Angle value:** `angle`

| angle | **Output** |
| ----- | ----- |
| 60.0 | 0.577350269189626 |
| -60.0 | -0.577350269189626 |

***

### Example 3: Null case

**Argument values:**

* **Angle unit:** `radians`
* **Angle value:** `angle`

| angle | **Output** |
| ----- | ----- |
| *null* | *null* |

***
