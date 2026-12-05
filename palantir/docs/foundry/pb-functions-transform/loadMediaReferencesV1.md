---
title: "Documentation | Pipeline Builder Transforms > Get media references (datasets)"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/loadMediaReferencesV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Get media references (datasets)

> Supported in: Batch

Produces a dataset containing media references and basic metadata for files in a dataset.

**Transform categories**: File

## Declared arguments

* **Dataset:** Dataset of files to load media references for.<br>*Files*
* *optional* **Forces the mime type:** Forces the mime type value for each media reference. If not set, then each file will be read to detect a mime type.<br>*Enum\<BMP, CSV, FLAC, H264, JP2K, JPEG, JSON, MP4, MP4\_AUDIO, MPEG, and more ...>*
