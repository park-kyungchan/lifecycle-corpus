---
title: "Documentation | Pipeline Builder Expressions > Convert between distance units"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/convertDistanceV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Convert between distance units

> Supported in: Batch, Faster, Streaming

**Expression categories:** Numeric

## Declared arguments

* **Amount of current unit:** *no description*<br>*Expression\<DefiniteNumeric>*
* **Current unit:** The unit prior to conversion.<br>*Enum\<Centimeter, Data mile, Decameter, Decimeter, Foot, Hectometer, Inch, Kilometer, Meter, Mile, and more ...>*
* **Target unit:** The desired unit after conversion.<br>*Enum\<Centimeter, Data mile, Decameter, Decimeter, Foot, Hectometer, Inch, Kilometer, Meter, Mile, and more ...>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Amount of current unit:** `kilometers`
* **Current unit:** `kilometer`
* **Target unit:** `meter`

| kilometers | **Output** |
| ----- | ----- |
| 1 | 1000.0 |

***

### Example 2: Null case

**Argument values:**

* **Amount of current unit:** `kilometers`
* **Current unit:** `kilometer`
* **Target unit:** `meter`

| kilometers | **Output** |
| ----- | ----- |
| *null* | *null* |

***
