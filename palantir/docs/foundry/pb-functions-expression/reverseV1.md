---
title: "Documentation | Pipeline Builder Expressions > Reverse"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/reverseV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Reverse

> Supported in: Batch, Faster

Reverses the order of the characters in a string or the elements in an array.

**Expression categories:** Array, String

## Declared arguments

* **Expression:** String or array to reverse.<br>*Expression\<T>*

**Type variable bounds:** *T accepts Array\<AnyType> | String*

**Output type:** *T*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** \[ 1, 2, 3 ]

**Output:** \[ 3, 2, 1 ]

***

### Example 2: Base case

**Argument values:**

* **Expression:** Hello World

**Output:** dlroW olleH

***

### Example 3: Base case

**Argument values:**

* **Expression:** añb€

**Output:** €bña

***

### Example 4: Null case

**Argument values:**

* **Expression:** `array`

| array | **Output** |
| ----- | ----- |
| *null* | *null* |
| \[ 1, *null* ] | \[ *null*, 1 ] |

***

### Example 5: Null case

**Argument values:**

* **Expression:** `string`

| string | **Output** |
| ----- | ----- |
| *null* | *null* |

***

### Example 6: Edge case

**Argument values:**

* **Expression:** *empty string*

**Output:** *empty string*

***
