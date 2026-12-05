---
title: "Documentation | Pipeline Builder Expressions > Epoch milliseconds to timestamp"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/epochMillisToTimestampV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Epoch milliseconds to timestamp

> Supported in: Batch, Faster, Streaming

Converts from epoch milliseconds to timestamp in UTC.

**Expression categories:** Cast, Datetime

## Declared arguments

* **Expression:** Expression containing epoch milliseconds to convert.<br>*Expression\<Double | Long>*

**Output type:** *Timestamp*

## Examples

### Example 1: Base case

**Description:** You can convert epoch timestamps in milliseconds to the timestamp type

**Argument values:**

* **Expression:** 1673964111000

**Output:** 2023-01-17T14:01:51Z

***

### Example 2: Null case

**Description:** Null columns remain null

**Argument values:**

* **Expression:** `input`

| input | **Output** |
| ----- | ----- |
| *null* | *null* |

***
