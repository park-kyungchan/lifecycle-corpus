---
title: "Documentation | Pipeline Builder Expressions > Bit shift right unsigned"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/bitShiftRightUnsignedV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bit shift right unsigned

> Supported in: Batch, Faster, Streaming

Shifts the given value a number of bits right, filling the vacated high bits with zeros. Byte and short values are widened to integers first. Only the lowest five bits of the number of bits are used for integers, and the lowest six for longs.

**Expression categories:** Binary

## Declared arguments

* **Expression:** The value to shift right.<br>*Expression\<Byte | Integer | Long | Short>*
* **Number of bits:** The number of bits to shift right by.<br>*Literal\<Integer>*

**Output type:** *Integer | Long*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`
* **Number of bits:** 2

| value | **Output** |
| ----- | ----- |
| 8 | 2 |
| -8 | 1073741822 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`
* **Number of bits:** 2

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
