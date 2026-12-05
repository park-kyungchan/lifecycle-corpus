---
title: "Documentation | Pipeline Builder Expressions > Array repeat element"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/arrayRepeatElementV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Array repeat element

> Supported in: Batch, Faster

Returns an array containing `element` repeated `count` times. Returns an empty array if `count` is zero or negative, and null if `count` is null. A null `element` gives an array of nulls.

**Expression categories:** Array

## Declared arguments

* **Count:** Number of times to repeat 'element'.<br>*Expression\<Integer>*
* **Element:** Element to be repeated.<br>*Expression\<T>*

**Type variable bounds:** *T accepts AnyType*

**Output type:** *Array\<T>*

## Examples

### Example 1: Base case

**Argument values:**

* **Count:** 2
* **Element:** \[ 1, 2 ]

**Output:** \[ \[ 1, 2 ], \[ 1, 2 ] ]

***

### Example 2: Base case

**Argument values:**

* **Count:** 3
* **Element:** a

**Output:** \[ a, a, a ]

***

### Example 3: Null case

**Argument values:**

* **Count:** `count`
* **Element:** `element`

| element | count | **Output** |
| ----- | ----- | ----- |
| *null* | 2 | \[ *null*, *null* ] |
| 1 | *null* | *null* |
| *null* | *null* | *null* |

***

### Example 4: Edge case

**Argument values:**

* **Count:** `count`
* **Element:** `element`

| element | count | **Output** |
| ----- | ----- | ----- |
| 1 | 0 | \[  ] |
| 1 | -2 | \[  ] |

***
