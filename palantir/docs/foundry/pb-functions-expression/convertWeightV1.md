---
title: "Documentation | Pipeline Builder Expressions > Convert between weight units"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/convertWeightV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Convert between weight units

> Supported in: Batch, Faster, Streaming

**Expression categories:** Numeric

## Declared arguments

* **Amount of current unit:** *no description*<br>*Expression\<DefiniteNumeric>*
* **Current unit:** The unit prior to conversion.<br>*Enum\<Centigram, Decagram, Decigram, Grain, Gram, Hectogram, Kilogram, Long hundredweight, Megagram, Metric ton, and more ...>*
* **Target unit:** The desired unit after conversion.<br>*Enum\<Centigram, Decagram, Decigram, Grain, Gram, Hectogram, Kilogram, Long hundredweight, Megagram, Metric ton, and more ...>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Amount of current unit:** `kilograms`
* **Current unit:** `kilogram`
* **Target unit:** `gram`

| kilograms | **Output** |
| ----- | ----- |
| 5 | 5000.0 |

***

### Example 2: Base case

**Argument values:**

* **Amount of current unit:** `kilograms`
* **Current unit:** `kilogram`
* **Target unit:** `gram`

| kilograms | **Output** |
| ----- | ----- |
| *null* | *null* |

***
