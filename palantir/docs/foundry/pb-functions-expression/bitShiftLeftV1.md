---
title: "Documentation | Pipeline Builder Expressions > Bit shift left"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/bitShiftLeftV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bit shift left

> Supported in: Batch, Faster, Streaming

Shift the given value a number of bits left.

**Expression categories:** Binary

## Declared arguments

* **Expression:** The value to shift left.<br>*Expression\<E>*
* **Number of bits:** The number of bits to shift left by.<br>*Literal\<Integer>*

**Type variable bounds:** *E accepts Byte | Integer | Long | Short*

**Output type:** *E*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 1

| number | **Output** |
| ----- | ----- |
| 1 | 2 |

***

### Example 2: Base case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 5

| number | **Output** |
| ----- | ----- |
| 12345678910 | 395061725120 |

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
| -2147483648 | 0 |

***

### Example 5: Edge case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** 10

| number | **Output** |
| ----- | ----- |
| 2147483647 | -1024 |

***

### Example 6: Edge case

**Argument values:**

* **Expression:** `number`
* **Number of bits:** -10

| number | **Output** |
| ----- | ----- |
| 1 | 4194304 |

***
