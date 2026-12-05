---
title: "Documentation | Pipeline Builder Expressions > Base 64 decode to string"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/base64DecodeToStringV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Base 64 decode to string

> Supported in: Batch, Faster, Streaming

Base64 decode the given expression. Uses utf-8 encoding for binary.

**Expression categories:** Binary, Cast, String

## Declared arguments

* **Expression:** String or binary expression to decode from base64.<br>*Expression\<Binary | String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `encoded`

| encoded | **Output** |
| ----- | ----- |
| Wm05dg== | foo |
| WW1GeQ== | bar |

***

### Example 2: Base case

**Argument values:**

* **Expression:** `encoded`

| encoded | **Output** |
| ----- | ----- |
| Zm9v | foo |
| YmFy | bar |

***

### Example 3: Null case

**Argument values:**

* **Expression:** `encoded`

| encoded | **Output** |
| ----- | ----- |
| *null* | *null* |

***

### Example 4: Null case

**Argument values:**

* **Expression:** `encoded`

| encoded | **Output** |
| ----- | ----- |
| *null* | *null* |

***
