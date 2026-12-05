---
title: "Documentation | Pipeline Builder Expressions > Bitwise or"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/bitwiseOrV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bitwise or

> Supported in: Batch, Faster

Returns the bits set in either of two integral values. If either value is null, returns null.

**Expression categories:** Binary

## Declared arguments

* **Left:** The first integral value.<br>*Expression\<T1>*
* **Right:** The second integral value.<br>*Expression\<T2>*

**Type variable bounds:** *T1 accepts Byte | Integer | Long | Short*, *T2 accepts Byte | Integer | Long | Short*

**Output type:** *Byte | Integer | Long | Short*

## Examples

### Example 1: Base case

**Argument values:**

* **Left:** 12
* **Right:** 10

**Output:** 14

***

### Example 2: Base case

**Argument values:**

* **Left:** -16
* **Right:** 3

**Output:** -13

***

### Example 3: Null case

**Argument values:**

* **Left:** *null*
* **Right:** 10

**Output:** *null*

***

### Example 4: Null case

**Argument values:**

* **Left:** 12
* **Right:** *null*

**Output:** *null*

***

### Example 5: Edge case

**Description:** The narrower value is widened to the type of the wider one.

**Argument values:**

* **Left:** 12
* **Right:** 10

**Output:** 14

***
