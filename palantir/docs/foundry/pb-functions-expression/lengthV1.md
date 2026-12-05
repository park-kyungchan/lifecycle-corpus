---
title: "Documentation | Pipeline Builder Expressions > Length"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/lengthV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Length

> Supported in: Batch, Faster, Streaming

Returns the length of each value in a string column or an array column.

**Expression categories:** Array, Numeric

## Declared arguments

* **Expression:** The expression to compute the length of.<br>*Expression\<Array\<AnyType> | Binary | Map\<AnyType, AnyType> | String>*

**Output type:** *Integer*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `string`

| string | **Output** |
| ----- | ----- |
| hello | 5 |
| bye | 3 |

***
