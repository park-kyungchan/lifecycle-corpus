---
title: "Documentation | Pipeline Builder Expressions > All of"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/allOfV2/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# All of

> Supported in: Batch, Faster

Calculate the boolean 'and' of an aggregate, using SQL ANSI semantics for null values.

**Expression categories:** Aggregate

## Declared arguments

* **Expression:** The column on which to compute 'all'.<br>*Expression\<Boolean>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| true |
| false |
| true |

**Outputs:** false

***

### Example 2: Null case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| *null* |
| *null* |

**Outputs:** *null*

***

### Example 3: Null case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| true |
| true |
| *null* |

**Outputs:** true

***
