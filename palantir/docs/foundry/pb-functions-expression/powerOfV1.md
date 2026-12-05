---
title: "Documentation | Pipeline Builder Expressions > Power of"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/powerOfV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Power of

> Supported in: Batch, Faster, Streaming

Calculates power of expression to exponent. If any of the values is null, returns null.

**Expression categories:** Numeric

## Declared arguments

* **Exponent:** The exponent for the power of.<br>*Expression\<Numeric>*
* **Expression:** The base for the power of.<br>*Expression\<Numeric>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Exponent:** 3
* **Expression:** 10

**Output:** 1000.0

***

### Example 2: Base case

**Argument values:**

* **Exponent:** 3.0
* **Expression:** 10

**Output:** 1000.0

***

### Example 3: Null case

**Description:** Whenever one of the arguments is null, the output will be null.

**Argument values:**

* **Exponent:** *null*
* **Expression:** 10

**Output:** *null*

***

### Example 4: Null case

**Description:** Whenever one of the arguments is null, the output will be null.

**Argument values:**

* **Exponent:** 3
* **Expression:** *null*

**Output:** *null*

***
