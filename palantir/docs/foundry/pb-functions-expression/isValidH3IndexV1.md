---
title: "Documentation | Pipeline Builder Expressions > Is valid H3 index"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/isValidH3IndexV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Is valid H3 index

> Supported in: Batch, Faster, Streaming

Returns true if the input is a valid H3 index string.

**Expression categories:** Geospatial

## Declared arguments

* **Expression:** *no description*<br>*Expression\<String>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `h3`

| h3 | **Output** |
| ----- | ----- |
| 862a1072fffffff | true |
| not an h3 value | false |

***
