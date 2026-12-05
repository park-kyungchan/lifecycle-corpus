---
title: "Documentation | Pipeline Builder Expressions > Modulo"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/moduloV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Modulo

> Supported in: Batch, Faster, Streaming

Returns modulus of an expression.

**Expression categories:** Numeric

## Declared arguments

* **Denominator:** The divisor for the modulus operation.<br>*Expression\<DefiniteNumeric>*
* **Numerator:** The value to compute the modulus of.<br>*Expression\<DefiniteNumeric>*

**Output type:** *DefiniteNumeric*

## Examples

### Example 1: Base case

**Argument values:**

* **Denominator:** 4
* **Numerator:** 10.123

**Output:** 2.123

***

### Example 2: Null case

**Argument values:**

* **Denominator:** 2
* **Numerator:** *null*

**Output:** *null*

***

### Example 3: Edge case

**Argument values:**

* **Denominator:** 0
* **Numerator:** 7

**Output:** *null*

***
