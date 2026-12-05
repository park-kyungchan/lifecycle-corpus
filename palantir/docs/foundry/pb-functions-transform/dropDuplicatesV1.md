---
title: "Documentation | Pipeline Builder Transforms > Drop duplicates"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/dropDuplicatesV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Drop duplicates

> Supported in: Batch, Faster

Drops duplicate rows from the input.

**Transform categories**: Other

## Declared arguments

* **Dataset:** Dataset to deduplicate rows.<br>*Table*
* *optional* **Column subset:** If any columns are specified only those will be used when determining uniqueness.<br>*Set\<Column\<AnyType>>*

## Examples

### Example 1: Base case

**Argument values:**

* **Dataset:** ri.foundry.main.dataset.aggregate
* **Column subset:** {`tail_number`}

**Input:**

| tail\_number | airline | miles | factor |
| ----- | ----- | ----- | ----- |
| XB-123 | foundry air | 124 | 2 |
| MT-222 | new airline | 1123 | 5 |
| XB-123 | foundry airline | 335 | 5 |
| MT-222 | new air | 565 | 4 |
| KK-452 | new air | 222 | 1 |
| XB-123 | foundry airline | 1134 | 3 |

**Output:**

| tail\_number | airline | miles | factor |
| ----- | ----- | ----- | ----- |
| XB-123 | foundry air | 124 | 2 |
| MT-222 | new airline | 1123 | 5 |
| KK-452 | new air | 222 | 1 |

***

### Example 2: Base case

**Description:** No subset looks for exact duplicates.

**Argument values:**

* **Dataset:** ri.foundry.main.dataset.aggregate
* **Column subset:** {}

**Input:**

| tail\_number | airline | miles | factor |
| ----- | ----- | ----- | ----- |
| XB-123 | foundry air | 124 | 2 |
| XB-123 | foundry air | 124 | 2 |
| XB-123 | foundry air | 124 | 2 |
| MT-222 | new airline | 1123 | 5 |
| MT-222 | new airline | 1123 | 5 |

**Output:**

| tail\_number | airline | miles | factor |
| ----- | ----- | ----- | ----- |
| XB-123 | foundry air | 124 | 2 |
| MT-222 | new airline | 1123 | 5 |

***
