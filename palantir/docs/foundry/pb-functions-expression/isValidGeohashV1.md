---
title: "Documentation | Pipeline Builder Expressions > Is valid Geohash"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/isValidGeohashV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Is valid Geohash

> Supported in: Batch, Faster, Streaming

Returns true if the input is a valid Geohash input string.

**Expression categories:** Geospatial

## Declared arguments

* **Expression:** Geohash to check.<br>*Expression\<String>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `geohash`

| geohash | **Output** |
| ----- | ----- |
| sk4d | true |
| dt9zy9cg36j7 | true |
| not a Geohash string | false |
| *null* | false |

***
