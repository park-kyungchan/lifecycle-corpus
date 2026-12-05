---
title: "Documentation | Pipeline Builder Transforms > Manually entered table"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/manuallyEnteredTableV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Manually entered table

> Supported in: Batch, Faster, Streaming

Uses manually entered table data to create an output.

**Transform categories**: Other

## Declared arguments

* **Rows:** A list of structs representing rows, with struct fields representing column names and values.<br>*List\<Literal\<Struct>>*
* *optional* **Schema:** A schema to be used if present for column names and types. If undefined, rows must be nonempty and will be used to infer the schema.<br>*Type\<Struct>*

## Examples

### Example 1: Base case

**Argument values:**

* **Rows:** \[{<br> **airline**: foundry airlines,<br> **flight\_code**: 112,<br> **flight\_number**: XB-123,<br>}, {<br> **airline**: foundry airlines,<br> **flight\_code**: 533,<br> **flight\_number**: MT-444,<br>}, {<br> **airline**: new air,<br> **flight\_code**: 934,<br> **flight\_number**: KK-123,<br>}]
* **Schema:** Struct\<flight\_code:Integer, flight\_number:String, airline:String>

**Inputs:**

**Output:**

| flight\_code | flight\_number | airline |
| ----- | ----- | ----- |
| 112 | XB-123 | foundry airlines |
| 533 | MT-444 | foundry airlines |
| 934 | KK-123 | new air |

***
