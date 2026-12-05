---
title: "Documentation | Pipeline Builder Expressions > Convert to binary string"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/binaryStringV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Convert to binary string

> Supported in: Batch, Faster, Streaming

Writes an integer in binary digits, with a negative integer as its 64-bit two's complement.

**Expression categories:** Numeric, String

## Declared arguments

* **Expression:** Integer to write in binary.<br>*Expression\<Byte | Integer | Long | Short>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| 13 | 1101 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`

| value | **Output** |
| ----- | ----- |
| *null* | *null* |

***
