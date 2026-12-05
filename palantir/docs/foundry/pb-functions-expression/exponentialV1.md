---
title: "Documentation | Pipeline Builder Expressions > Exponential"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/exponentialV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Exponential

> Supported in: Batch, Faster, Streaming

Calculates the exponential, e^x, of a column.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Exponent value.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** 2.0

**Output:** 7.38905609893

***

### Example 2: Null case

**Argument values:**

* **Expression:** *null*

**Output:** *null*

***
