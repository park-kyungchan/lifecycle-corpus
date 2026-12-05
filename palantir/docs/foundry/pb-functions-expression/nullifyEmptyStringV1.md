---
title: "Documentation | Pipeline Builder Expressions > Nullify empty string"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/nullifyEmptyStringV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Nullify empty string

> Supported in: Batch, Faster, Streaming

Convert empty strings to null.

**Expression categories:** String

## Declared arguments

* **Expression:** *no description*<br>*Expression\<String>*

**Output type:** *String*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** *empty string*

**Output:** *null*

***

### Example 2: Base case

**Argument values:**

* **Expression:** hello world

**Output:** hello world

***

### Example 3: Null case

**Argument values:**

* **Expression:** *null*

**Output:** *null*

***
