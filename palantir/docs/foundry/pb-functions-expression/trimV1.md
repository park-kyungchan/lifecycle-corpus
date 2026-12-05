---
title: "Documentation | Pipeline Builder Expressions > Trim whitespace"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/trimV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Trim whitespace

> Supported in: Batch, Faster, Streaming

Trims the given characters from the beginning and end of a string. Without characters, trims whitespace, defined as characters in any of: 1) Unicode's \p{whitespace} set, 2) Java's String#trim() method, or 3) Java's Character#isWhitespace() method.

**Expression categories:** Data preparation, String

## Declared arguments

* **Expression:** Input string to trim.<br>*Expression\<String>*
* *optional* **Characters:** Each character in this string is removed from both ends. Defaults to whitespace.<br>*Expression\<String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:**    hello world
* **Characters:** *null*

**Output:** hello world

***

### Example 2: Base case

**Argument values:**

* **Expression:** xyxhello worldyx
* **Characters:** xy

**Output:** hello world

***

### Example 3: Null case

**Argument values:**

* **Expression:** *null*
* **Characters:** *null*

**Output:** *null*

***

### Example 4: Null case

**Argument values:**

* **Expression:** `string`
* **Characters:** `characters`

| string | characters | **Output** |
| ----- | ----- | ----- |
| *null* | x | *null* |
| xhellox | *null* | *null* |

***
