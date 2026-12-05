---
title: "Documentation | Pipeline Builder Expressions > Bit shift right"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/bitShiftRightV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bit shift right

> Supported in: Batch, Faster, Streaming

Shift the given value a number of bits right.

**Expression categories:** Binary

## Declared arguments

* **Expression:** The value to shift right.<br>*Expression\<E>*
* **Number of bits:** The number of bits to shift right by.<br>*Literal\<Integer>*

**Type variable bounds:** *E accepts Byte | Integer | Long | Short*

**Output type:** *E*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 1

| number | **Output** |
| ----- | ----- |
| 1 | 0 |

***

### Example 2: Base case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 5

| number | **Output** |
| ----- | ----- |
| 12345678910 | 385802465 |

***

### Example 3: Null case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 1

| number | **Output** |
| ----- | ----- |
| *null* | *null* |

***

### Example 4: Edge case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 100

| number | **Output** |
| ----- | ----- |
| 2147483647 | 134217727 |

***

### Example 5: Edge case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 10

| number | **Output** |
| ----- | ----- |
| -2147483648 | -2097152 |

***

### Example 6: Edge case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** -10

| number | **Output** |
| ----- | ----- |
| 1 | 0 |

***
