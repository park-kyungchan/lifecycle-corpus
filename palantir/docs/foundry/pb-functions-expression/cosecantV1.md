---
title: "Documentation | Pipeline Builder Expressions > Cosecant"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/cosecantV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Cosecant

> Supported in: Batch, Faster, Streaming

Takes the cosecant of an angle.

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
| 1.0 | 1.1883951057781212 |
| -1.0 | -1.1883951057781212 |
| 0.5 | 2.085829642933488 |

***

### Example 2: Base case

**Argument values:**

* **Angle unit:** `degrees`
* **Angle value:** `angle`

| angle | **Output** |
| ----- | ----- |
| 45.0 | 1.4142135623730951 |
| 90.0 | 1.0 |
| -90.0 | -1.0 |

***

### Example 3: Null case

**Argument values:**

* **Angle unit:** `radians`
* **Angle value:** `angle`

| angle | **Output** |
| ----- | ----- |
| *null* | *null* |

***
