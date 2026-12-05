---
title: "Documentation | Pipeline Builder Transforms > Extract file metadata from dataset as rows"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/extractFileMetadataAsRowsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract file metadata from dataset as rows

> Supported in: Batch, Faster

Reads file metadata as rows from a dataset of files.

**Transform categories**: File

## Declared arguments

* **Dataset:** Dataset of files.<br>*Files*
* **Dataset information to include:** Additional metadata columns to include.<br>*Set\<Enum\<File modified timestamp, File size in bytes, Include input dataset branch, Input dataset rid>>*
