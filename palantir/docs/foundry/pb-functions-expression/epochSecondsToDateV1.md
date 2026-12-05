---
title: "Documentation | Pipeline Builder Expressions > Epoch seconds to date"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/epochSecondsToDateV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Epoch seconds to date

> Supported in: Batch, Faster, Streaming

Converts from epoch seconds to date in UTC.

**Expression categories:** Cast, Datetime

## Declared arguments

* **Expression:** Epoch seconds expressions.<br>*Expression\<Double | Integer | Long>*

**Output type:** *Date*

## Examples

### Example 1: Base case

**Description:** You can convert epoch timestamps to the date type

**Argument values:**

* **Expression:** 1673964111

**Output:** 2023-01-17

***

### Example 2: Null case

**Description:** Null columns remain null

**Argument values:**

* **Expression:** `input`

| input | **Output** |
| ----- | ----- |
| *null* | *null* |

***
