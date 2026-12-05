---
title: "Documentation | Pipeline Builder Expressions > Base64 decode"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/base64DecodeV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Base64 decode

> Supported in: Batch, Faster, Streaming

Base64 decode the given expression.

**Expression categories:** Binary, Cast

## Declared arguments

* **Expression:** Expression to base64 decode.<br>*Expression\<String>*

**Output type:** *Binary*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `city_base64`

| city\_base64 | **Output** |
| ----- | ----- |
| TG9uZG9u | TG9uZG9u |
| Q29wZW5oYWdlbg== | Q29wZW5oYWdlbg== |
| TmV3IFlvcms= | TmV3IFlvcms= |

***
