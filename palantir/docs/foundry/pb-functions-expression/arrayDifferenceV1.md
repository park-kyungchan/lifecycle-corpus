---
title: "Documentation | Pipeline Builder Expressions > Array difference"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/arrayDifferenceV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Array difference

> Supported in: Batch, Faster, Streaming

Returns all unique elements in the `left` array that are not in the `right` array.

**Expression categories:** Array

## Declared arguments

* **Left array:** The array to remove elements from.<br>*Expression\<Array\<T>>*
* **Right array:** The array whose elements are removed from the left array.<br>*Expression\<Array\<T>>*

**Type variable bounds:** *T accepts AnyType*

**Output type:** *Array\<T>*

## Examples

### Example 1: Base case

**Argument values:**

* **Left array:** \[ 1, 2, 3 ]
* **Right array:** \[ 2, 3, 4 ]

**Output:** \[ 1 ]

***

### Example 2: Null case (ANSI mode on)

**Argument values:**

* **Left array:** `first_array`
* **Right array:** `second_array`

| first\_array | second\_array | **Output** |
| ----- | ----- | ----- |
| \[ 1, 2, 3 ] | \[ 2, 3, 4 ] | \[ 1 ] |
| \[ 1, 2, 3 ] | *null* | *null* |
| *null* | \[ 1, 2, 3 ] | *null* |
| *null* | *null* | *null* |
| \[ 1, *null* ] | \[ *null* ] | \[ 1 ] |
| \[ 1, *null* ] | \[ 2 ] | \[ 1, *null* ] |

***

### Example 3: Null case (ANSI mode off)

**Argument values:**

* **Left array:** `first_array`
* **Right array:** `second_array`

| first\_array | second\_array | **Output** |
| ----- | ----- | ----- |
| \[ 1, 2, 3 ] | *null* | \[ 1, 2, 3 ] |
| *null* | \[ 1, 2, 3 ] | *null* |
| *null* | *null* | *null* |
| \[ 1, *null* ] | \[ *null* ] | \[ 1 ] |
| \[ 1, *null* ] | \[ 2 ] | \[ 1, *null* ] |

***

### Example 4: Edge case

**Description:** Duplicates in the left array will be removed.

**Argument values:**

* **Left array:** \[ 1, 1, 2, 3 ]
* **Right array:** \[ 2, 3, 4 ]

**Output:** \[ 1 ]

***
