---
title: "Documentation | Pipeline Builder Transforms > Extract rows from an XML file"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/xmlTagExtractV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract rows from an XML file

> Supported in: Batch

Reads a dataset of files and parses each XML file into rows.

**Transform categories**: File

## Declared arguments

* **Dataset:** Dataset of files to process.<br>*Files*
* **Schema:** Schema definition used when parsing the xml files.<br>*Type\<Struct>*
* **XML tag:** XML tag that will be used as basis to generate one row per tag.<br>*Literal\<String>*
* *optional* **Attribute prefix:** Prefix for attributes on tags.<br>*Literal\<String>*
* *optional* **Encoding:** The encoding type (character set) of the input file.<br>*Enum\<ISO\_8859\_1, US\_ASCII, UTF\_16, UTF\_16BE, UTF\_16LE, UTF\_8, Windows-31J>*
* *optional* **Value tag:** The tag used for the value when there are attributes in the element having no child.<br>*Literal\<String>*
