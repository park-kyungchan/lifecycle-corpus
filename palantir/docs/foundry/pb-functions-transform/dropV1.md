---
title: "Documentation | Pipeline Builder Transforms > Drop columns"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/dropV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Drop columns

> Supported in: Batch, Faster, Streaming

Transforms input dataset by dropping the specified columns.

**Transform categories**: Popular

## Declared arguments

* **Columns to drop:** List of columns to drop.<br>*Set\<Column\<AnyType>>*
* **Dataset:** Dataset to drop columns from.<br>*Table*

## Examples

### Example 1: Base case

**Argument values:**

* **Columns to drop:** {`miles`}
* **Dataset:** ri.foundry.main.dataset.a

**Input:**

| airline | miles | airports |
| ----- | ----- | ----- |
| foundry airways | 3000 | \[ JFK, SFO ] |

**Output:**

| airline | airports |
| ----- | ----- |
| foundry airways | \[ JFK, SFO ] |

***
