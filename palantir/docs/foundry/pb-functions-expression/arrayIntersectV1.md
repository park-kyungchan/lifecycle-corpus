---
title: "Documentation | Pipeline Builder Expressions > Array intersect"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/arrayIntersectV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Array intersect

> Supported in: Batch, Faster, Streaming

Removes duplicates and intersects a list of arrays.

**Expression categories:** Array

## Declared arguments

* **Expressions:** A list of arrays to intersect.<br>*List\<Expression\<Array\<T>>>*

**Type variable bounds:** *T accepts AnyType*

**Output type:** *Array\<T>*

## Examples

### Example 1: Base case

**Argument values:**

* **Expressions:** \[\[ 1, 2, 3 ], \[ 3, 4 ]]

**Output:** \[ 3 ]

***

### Example 2: Base case

**Argument values:**

* **Expressions:** \[\[ 1, 2, 3 ], \[ 3, 4 ], \[ 2, 3 ]]

**Output:** \[ 3 ]

***

### Example 3: Base case

**Description:** Duplicates are removed.

**Argument values:**

* **Expressions:** \[\[ 1, 1 ], \[ 1 ]]

**Output:** \[ 1 ]

***

### Example 4: Null case (ANSI mode on)

**Argument values:**

* **Expressions:** \[`first_array`, `second_array`]

| first\_array | second\_array | **Output** |
| ----- | ----- | ----- |
| \[ 1, 2, 3 ] | \[ 3 ] | \[ 3 ] |
| \[ 1, 2, 3 ] | *null* | *null* |
| *null* | *null* | *null* |
| \[ 1, *null* ] | \[ *null*, 3 ] | \[ *null* ] |

***

### Example 5: Null case (ANSI mode off)

**Argument values:**

* **Expressions:** \[`first_array`, `second_array`]

| first\_array | second\_array | **Output** |
| ----- | ----- | ----- |
| \[ 1, 2, 3 ] | *null* | \[  ] |
| *null* | *null* | \[  ] |

***
