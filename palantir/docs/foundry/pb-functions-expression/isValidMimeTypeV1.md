---
title: "Documentation | Pipeline Builder Expressions > Is valid MIME type"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/isValidMimeTypeV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Is valid MIME type

> Supported in: Batch, Faster, Streaming

Returns true if the input is a valid MIME type.

**Expression categories:** Boolean, Other

## Declared arguments

* **Expression:** String representing a MIME type.<br>*Expression\<String>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `mimeType`

| mimeType | **Output** |
| ----- | ----- |
| application/pdf | true |
| not a MIME type | false |

***
