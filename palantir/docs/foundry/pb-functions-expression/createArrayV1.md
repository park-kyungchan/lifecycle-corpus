---
title: "Documentation | Pipeline Builder Expressions > Create array"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/createArrayV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create array

> Supported in: Batch, Faster, Streaming

Creates an array from the columns provided.

**Expression categories:** Array

## Declared arguments

* **Expressions:** A list of expressions to create arrays from.<br>*List\<Expression\<T>>*

**Type variable bounds:** *T accepts AnyType*

**Output type:** *Array\<T>*

## Examples

### Example 1: Base case

**Argument values:**

* **Expressions:** \[1, 2, 3]

**Output:** \[ 1, 2, 3 ]

***

### Example 2: Base case

**Argument values:**

* **Expressions:** \[\[ 1 ], \[ 2 ]]

**Output:** \[ \[ 1 ], \[ 2 ] ]

***

### Example 3: Null case

**Argument values:**

* **Expressions:** \[1, *null*, 3]

**Output:** \[ 1, *null*, 3 ]

***
