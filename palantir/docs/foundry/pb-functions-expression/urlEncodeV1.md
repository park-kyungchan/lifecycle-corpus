---
title: "Documentation | Pipeline Builder Expressions > Url encode"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/urlEncodeV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Url encode

> Supported in: Batch, Faster, Streaming

Percent-encodes a string to be sent in a url.

**Expression categories:** String

## Declared arguments

* **Expression:** The expression to url encode.<br>*Expression\<String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `string`

| string | **Output** |
| ----- | ----- |
| raw\_string\_with\_no\_special\_characters | raw\_string\_with\_no\_special\_characters |
| test/api?string=3 | test%2Fapi%3Fstring%3D3 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** *null*

**Output:** *null*

***
