---
title: "Documentation | Pipeline Builder Expressions > Gzip decompress"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/gzipDecompressV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Gzip decompress

> Supported in: Batch, Faster, Streaming

Decompresses gzip-compressed binary into a string.

**Expression categories:** File

## Declared arguments

* **Expression:** *no description*<br>*Expression\<Binary>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `gzip`

| gzip | **Output** |
| ----- | ----- |
| H4sIAAAAAAAA//NIzcnJ11Eozy/KSVEEAObG5usNAAAA | Hello, world! |

***
