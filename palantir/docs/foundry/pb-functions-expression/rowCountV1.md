---
title: "Documentation | Pipeline Builder Expressions > Row count"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/rowCountV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Row count

> Supported in: Batch, Faster, Streaming

Counts the number of non null rows in a group.

**Expression categories:** Aggregate

## Declared arguments

* *optional* **Expression:** *no description*<br>*Expression\<AnyType>*

**Output type:** *Long*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| 2 |
| 4 |
| 3 |

**Outputs:** 3

***

### Example 2: Null case

**Argument values:**

* **Expression:** `values`

**Given input table:**

| values |
| ----- |
| 2 |
| *null* |
| 3 |

**Outputs:** 2

***
