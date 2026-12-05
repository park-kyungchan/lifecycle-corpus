---
title: "Documentation | Pipeline Builder Expressions > Timestamp to epoch millis"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/timestampToEpochMillisV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Timestamp to epoch millis

> Supported in: Batch, Faster, Streaming

Converts from timestamp in UTC to epoch milliseconds.

**Expression categories:** Cast, Datetime

## Declared arguments

* **Timestamp:** Timestamp to convert to epoch milliseconds.<br>*Expression\<Timestamp>*

**Output type:** *Long*

## Examples

### Example 1: Base case

**Argument values:**

* **Timestamp:** 2022-10-01T09:00:00Z

**Output:** 1664614800000

***

### Example 2: Null case

**Argument values:**

* **Timestamp:** *null*

**Output:** *null*

***

### Example 3: Edge case

**Argument values:**

* **Timestamp:** 1970-01-01T00:00:01.001Z

**Output:** 1001

***
