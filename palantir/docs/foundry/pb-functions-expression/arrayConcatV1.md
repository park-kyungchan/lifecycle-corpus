---
title: "Documentation | Pipeline Builder Expressions > Array concat"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/arrayConcatV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Array concat

> Supported in: Batch, Faster, Streaming

Concatenates the provided arrays into a single array, without de-duplication.

**Expression categories:** Array

## Declared arguments

* **Expressions:** A list of arrays to concatenate.<br>*List\<Expression\<Array\<T>>>*

**Type variable bounds:** *T accepts AnyType*

**Output type:** *Array\<T>*

## Examples

### Example 1: Base case

**Argument values:**

* **Expressions:** \[\[ 1, 2, 3 ], \[ 4, 5 ]]

**Output:** \[ 1, 2, 3, 4, 5 ]

***

### Example 2: Base case

**Argument values:**

* **Expressions:** \[\[ 1, 2, 3 ], \[ 3, 4 ], \[ 4, 5 ]]

**Output:** \[ 1, 2, 3, 3, 4, 4, 5 ]

***

### Example 3: Base case

**Argument values:**

* **Expressions:** \[\[ 1, 2, 3 ], \[ 3, 4 ]]

**Output:** \[ 1, 2, 3, 3, 4 ]

***

### Example 4: Null case (ANSI mode on)

**Argument values:**

* **Expressions:** \[`first_array`, `second_array`]

| first\_array | second\_array | **Output** |
| ----- | ----- | ----- |
| \[ 1, 2 ] | \[ 3, 4 ] | \[ 1, 2, 3, 4 ] |
| \[ 1, 2, 3 ] | *null* | *null* |
| *null* | *null* | *null* |

***

### Example 5: Null case (ANSI mode off)

**Argument values:**

* **Expressions:** \[`first_array`, `second_array`]

| first\_array | second\_array | **Output** |
| ----- | ----- | ----- |
| \[ 1, 2 ] | \[ 3, 4 ] | \[ 1, 2, 3, 4 ] |
| \[ 1, 2, 3 ] | *null* | \[ 1, 2, 3 ] |
| *null* | *null* | \[  ] |

***
