---
title: "Documentation | Pipeline Builder Expressions > Extract email body"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/extractEmailBodyV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract email body

> Supported in: Batch

Extracts the email body from an email media item as either plain text or html.

**Expression categories:** Media

## Declared arguments

* **Media reference:** The email media item to extract the body from.<br>*Expression\<Media reference>*
* *optional* **Error handling:** Determines the behavior of the pipeline for inputs that fail to process.<br>*Enum\<FAIL, NULL>*
* *optional* **Output format:** The format to return the extracted email body as. Defaults to plain text.<br>*Enum\<HTML, Plain Text>*

**Output type:** *String*
