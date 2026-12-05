---
title: "Documentation | Pipeline Builder Expressions > Extract content from spreadsheets in JSON"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/spreadsheetJsonExtractionV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract content from spreadsheets in JSON

> Supported in: Batch

Extract content from all sheets a spreadsheet in JSON format.

**Expression categories:** Media

## Declared arguments

* **Media reference:** The spreadsheet to extract content from.<br>*Expression\<Media reference>*
* *optional* **Error handling:** Determines the behavior of the pipeline for inputs that fail to process.<br>*Enum\<FAIL, NULL>*
* *optional* **Output fields:** Output fields to include.<br>*Set\<Enum\<Merged cells, Table>>*

**Output type:** *Map\<String, Struct>*
