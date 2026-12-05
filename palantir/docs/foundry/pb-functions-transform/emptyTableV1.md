---
title: "Documentation | Pipeline Builder Transforms > Empty table"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/emptyTableV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Empty table

> Supported in: Batch, Faster, Streaming

Creates an empty table with the given schema and read mode.

**Transform categories**: Other

## Declared arguments

* **Schema:** A schema to be used for the output contract.<br>*Type\<Struct>*
* *optional* **Read mode:** The read mode of the empty dataset.<br>*Enum\<INCREMENTAL, SNAPSHOT, STREAM, UNKNOWN>*

## Examples

### Example 1: Base case

**Argument values:**

* **Schema:** Struct\<flight\_code:Integer, flight\_number:String, airline:String>
* **Read mode:** *null*

**Inputs:**

**Output:**

| flight\_code | flight\_number | airline |
| ----- | ----- | ----- |

***
