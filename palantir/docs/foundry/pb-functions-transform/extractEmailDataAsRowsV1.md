---
title: "Documentation | Pipeline Builder Transforms > Extract rows from a dataset of email files"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/extractEmailDataAsRowsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract rows from a dataset of email files

> Supported in: Batch

Reads a dataset of email files and parses each file into a row. Supported file extensions: .eml, .emltpl, and .msg.

**Transform categories**: File, Media

## Declared arguments

* **Dataset:** Dataset of email files to process.<br>*Files*
* **Email information to extract:** Metadata columns to include.<br>*Set\<Enum\<Attachments, Bcc, Body (HTML), Body (Plain), Cc, File Name, File Path, From, Headers, ID, and more ...>>*
