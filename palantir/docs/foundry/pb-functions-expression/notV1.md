---
title: "Documentation | Pipeline Builder Expressions > Not"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/notV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Not

> Supported in: Batch, Faster, Streaming

Returns the negated boolean value of a boolean expression.

**Expression categories:** Boolean

## Declared arguments

* **Expression:** The boolean value to negate.<br>*Expression\<Boolean>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `boolean`

| boolean | **Output** |
| ----- | ----- |
| true | false |
| false | true |

***

### Example 2: Null case

**Argument values:**

* **Expression:** *null*

**Output:** *null*

***
