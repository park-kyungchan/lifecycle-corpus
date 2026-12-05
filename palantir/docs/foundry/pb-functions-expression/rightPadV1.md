---
title: "Documentation | Pipeline Builder Expressions > Right pad string"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/rightPadV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Right pad string

> Supported in: Batch, Faster, Streaming

Right-pad the string column to width of length with pad. If the length of the string is greater than the length provided, it will be trimmed.

**Expression categories:** String

## Declared arguments

* **Expression:** The string expression to right-pad.<br>*Expression\<String>*
* **Length:** The width to pad the string to.<br>*Expression\<Integer>*
* **Pad:** The string used to pad.<br>*Expression\<String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** Hello world!
* **Length:** 15
* **Pad:** \*

**Output:** Hello world!\*\*\*

***

### Example 2: Null case (ANSI mode on)

**Argument values:**

* **Expression:** `String`
* **Length:** `Length`
* **Pad:** `Pad`

| String | Length | Pad | **Output** |
| ----- | ----- | ----- | ----- |
| *null* | 15 | \* | *null* |
| Hello world! | *null* | \* | *null* |
| Hello, world! | 15 | *null* | *null* |
| *null* | *null* | *null* | *null* |

***

### Example 3: Null case (ANSI mode off)

**Argument values:**

* **Expression:** `String`
* **Length:** `Length`
* **Pad:** `Pad`

| String | Length | Pad | **Output** |
| ----- | ----- | ----- | ----- |
| *null* | 15 | \* | *null* |
| Hello world! | *null* | \* | *empty string* |
| Hello, world! | 15 | *null* | Hello, world! |
| *null* | *null* | *null* | *null* |

***

### Example 4: Edge case

**Description:** Length less than the string will truncate the string.

**Argument values:**

* **Expression:** Hello world!
* **Length:** 5
* **Pad:** \*

**Output:** Hello

***

### Example 5: Edge case

**Description:** Length of 0 will remove the string.

**Argument values:**

* **Expression:** Hello world!
* **Length:** 0
* **Pad:** \*

**Output:** *empty string*

***
