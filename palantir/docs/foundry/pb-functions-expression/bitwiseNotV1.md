---
title: "Documentation | Pipeline Builder Expressions > Bitwise not"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/bitwiseNotV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bitwise not

> Supported in: Batch, Faster

Inverts every bit of an integral value. If the value is null, returns null.

**Expression categories:** Binary

## Declared arguments

* **Expression:** The value whose bits to invert.<br>*Expression\<Byte | Integer | Long | Short>*

**Output type:** *Byte | Integer | Long | Short*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** 5

**Output:** -6

***

### Example 2: Base case

**Argument values:**

* **Expression:** 12345678910

**Output:** -12345678911

***

### Example 3: Base case

**Argument values:**

* **Expression:** -1

**Output:** 0

***

### Example 4: Base case

**Argument values:**

* **Expression:** 0

**Output:** -1

***

### Example 5: Null case

**Argument values:**

* **Expression:** *null*

**Output:** *null*

***
