---
title: "Documentation | Pipeline Builder Transforms > Row size"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/rowSizeV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Row size

> Supported in: Batch

Estimates the size of a single row in the JVM.

**Transform categories**: Other

## Declared arguments

* **Dataset:** Dataset to calculate size of an individual row.<br>*Table*
* *optional* **Row size column alias:** Name of the column for the row estimate size value in bytes, defaults to 'size'.<br>*Literal\<String>*

## Examples

### Example 1: Base case

**Argument values:**

* **Dataset:** ri.foundry.main.dataset.a
* **Row size column alias:** size

**Input:**

| a |
| ----- |
| 1 |

**Output:**

| a | size |
| ----- | ----- |
| 1 | 16 |

***
