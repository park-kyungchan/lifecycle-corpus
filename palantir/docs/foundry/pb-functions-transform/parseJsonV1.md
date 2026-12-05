---
title: "Documentation | Pipeline Builder Transforms > Extract rows from a JSON file"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/parseJsonV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract rows from a JSON file

> Supported in: Batch

Reads a dataset of files and parses each JSON file into rows.

**Transform categories**: File, String, Struct

## Declared arguments

* **Allow JSON values to span multiple lines:** If off, a single JSON record must be entirely on one line. If on, a single JSON record may span multiple lines.<br>*Literal\<Boolean>*
* **Dataset:** Dataset of files to process.<br>*Files*
* **Schema:** Schema definition used when parsing the JSON files.<br>*Type\<Struct>*
