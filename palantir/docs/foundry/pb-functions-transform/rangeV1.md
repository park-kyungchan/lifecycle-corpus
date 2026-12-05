---
title: "Documentation | Pipeline Builder Transforms > Range"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/rangeV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Range

> Supported in: Batch, Faster

Creates a table with a single long column named "id", containing the values from start (inclusive) to end (exclusive) in increments of step.

**Transform categories**: Other

## Declared arguments

* **End:** The end of the range (exclusive).<br>*Literal\<Long>*
* *optional* **Start:** The first value of the range (inclusive).<br>*Literal\<Long>*
* *optional* **Step:** The increment between values. May be negative, but not zero.<br>*Literal\<Long>*

## Examples

### Example 1: Base case

**Argument values:**

* **End:** 10
* **Start:** 2
* **Step:** 3

**Inputs:**

**Output:**

| id |
| ----- |
| 2 |
| 5 |
| 8 |

***
