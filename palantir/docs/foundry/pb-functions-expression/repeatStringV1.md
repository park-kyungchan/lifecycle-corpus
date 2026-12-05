---
title: "Documentation | Pipeline Builder Expressions > Repeat string"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/repeatStringV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Repeat string

> Supported in: Batch, Faster

Repeats a string the given number of times. A count of zero or less gives an empty string.

**Expression categories:** String

## Declared arguments

* **Count:** The number of times to repeat the string.<br>*Expression\<Integer>*
* **Expression:** The string to repeat.<br>*Expression\<String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Count:** 3
* **Expression:** ab

**Output:** ababab

***

### Example 2: Null case

**Argument values:**

* **Count:** `count`
* **Expression:** `string`

| string | count | **Output** |
| ----- | ----- | ----- |
| *null* | 2 | *null* |
| ab | *null* | *null* |
| *null* | *null* | *null* |

***

### Example 3: Edge case

**Description:** A count of zero or less gives an empty string.

**Argument values:**

* **Count:** `count`
* **Expression:** `string`

| string | count | **Output** |
| ----- | ----- | ----- |
| ab | 1 | ab |
| ab | 0 | *empty string* |
| ab | -2 | *empty string* |
| *empty string* | 5 | *empty string* |

***
