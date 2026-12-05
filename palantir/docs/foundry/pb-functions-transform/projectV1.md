---
title: "Documentation | Pipeline Builder Transforms > Apply multiple expressions"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/projectV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Apply multiple expressions

> Supported in: Batch, Faster, Streaming

Transforms input dataset either by selecting columns or applying functions to columns.

**Transform categories**: Popular

## Declared arguments

* **Columns:** List of column transformations to apply to the dataset.<br>*List\<Expression\<AnyType>>*
* **Dataset:** Dataset to apply operations to.<br>*Table*
* **Keep remaining columns:** Keeps all columns not projected in the dataset.<br>*Literal\<Boolean>*

## Examples

### Example 1: Base case

**Argument values:**

* **Columns:** \[<br>alias(<br> alias: airline,<br> expression: `airline`,<br>)]
* **Dataset:** ri.foundry.main.dataset.a
* **Keep remaining columns:** false

**Input:**

| airline | miles |
| ----- | ----- |
| foundry airways | 2500 |
| new air | 3000 |

**Output:**

| airline |
| ----- |
| foundry airways |
| new air |

***

### Example 2: Edge case

**Argument values:**

* **Columns:** \[<br>alias(<br> alias: media\_column,<br> expression: media\_ref,<br>)]
* **Dataset:** ri.foundry.main.dataset.a
* **Keep remaining columns:** false

**Input:**

| pk |
| ----- |
| 1 |

**Output:**

| media\_column |
| ----- |
| media\_ref |

***
