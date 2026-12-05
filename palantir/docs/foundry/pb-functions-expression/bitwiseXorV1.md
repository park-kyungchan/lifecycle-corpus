---
title: "Documentation | Pipeline Builder Expressions > Bitwise xor"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/bitwiseXorV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bitwise xor

> Supported in: Batch, Faster

Returns the bits set in exactly one of two integral values. If either value is null, returns null.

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

**Output:** 6

***

### Example 2: Base case

**Argument values:**

* **Left:** -1
* **Right:** 5

**Output:** -6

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

**Output:** 6

***
