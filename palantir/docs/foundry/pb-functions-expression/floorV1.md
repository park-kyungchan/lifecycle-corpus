---
title: "Documentation | Pipeline Builder Expressions > Floor"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/floorV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Floor

> Supported in: Batch, Faster, Streaming

Returns floor of a given fractional value. A long is already whole, so it is returned unchanged.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** The value to floor.<br>*Expression\<Decimal | Double | Float | Long>*

**Output type:** *Decimal | Long*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** 10.123

**Output:** 10

***

### Example 2: Base case

**Description:** A long is returned unchanged.

**Argument values:**

* **Expression:** `number`

| number | **Output** |
| ----- | ----- |
| 5 | 5 |
| -3 | -3 |
| *null* | *null* |

***

### Example 3: Null case

**Argument values:**

* **Expression:** `number`

| number | **Output** |
| ----- | ----- |
| *null* | *null* |

***
