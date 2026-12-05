---
title: "Documentation | Pipeline Builder Transforms > Rename columns"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/renameColumnsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Rename columns

> Supported in: Batch, Faster, Streaming

Renames a set of columns.

**Transform categories**: Data preparation, Popular

## Declared arguments

* **Input dataset:** Source dataset containing columns to be renamed.<br>*Table*
* **Renames:** Renames from existing column names to new names.<br>*List\<Tuple\<Column\<AnyType>, Literal\<String>>>*

## Examples

### Example 1: Base case

**Argument values:**

* **Input dataset:** ri.foundry.main.dataset.a
* **Renames:** \[(`recently_serviced`, does\_not\_require\_service)]

**Input:**

| recently\_serviced | tail\_number | airline\_code |
| ----- | ----- | ----- |
| true | KK-150 | KK |
| false | XB-120 | XB |
| true | MT-190 | MT |

**Output:**

| does\_not\_require\_service | tail\_number | airline\_code |
| ----- | ----- | ----- |
| true | KK-150 | KK |
| false | XB-120 | XB |
| true | MT-190 | MT |

***
