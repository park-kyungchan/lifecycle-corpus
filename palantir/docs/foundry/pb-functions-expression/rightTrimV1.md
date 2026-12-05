---
title: "Documentation | Pipeline Builder Expressions > Right trim string"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/rightTrimV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Right trim string

> Supported in: Batch, Faster

Removes the given characters from the end of a string. Without characters, removes spaces only, not other whitespace.

**Expression categories:** Data preparation, String

## Declared arguments

* **Expression:** The string to trim.<br>*Expression\<String>*
* *optional* **Characters:** Each character in this string is removed. Defaults to a space.<br>*Expression\<String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:**    hello world
* **Characters:** *null*

**Output:**    hello world

***

### Example 2: Base case

**Argument values:**

* **Expression:** xyhello worldxyx
* **Characters:** xy

**Output:** xyhello world

***

### Example 3: Null case

**Argument values:**

* **Expression:** `string`
* **Characters:** `characters`

| string | characters | **Output** |
| ----- | ----- | ----- |
| *null* | x | *null* |
| hellox | *null* | *null* |
| *null* | *null* | *null* |

***

### Example 4: Edge case

**Description:** Without characters, only spaces are removed, not tabs, newlines or other whitespace.

**Argument values:**

* **Expression:** `string`
* **Characters:** *null*

| string | **Output** |
| ----- | ----- |
|   hello   |   hello |
| hello <br>	 | hello <br>	 |
| hello   | hello   |
|     | *empty string* |
| *empty string* | *empty string* |
| *null* | *null* |

***
