---
title: "Documentation | Pipeline Builder Expressions > Convert between time units"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/convertTimeV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Convert between time units

> Supported in: Batch, Faster, Streaming

**Expression categories:** Datetime

## Declared arguments

* **Amount of current unit:** *no description*<br>*Expression\<DefiniteNumeric>*
* **Current unit:** The unit prior to conversion.<br>*Enum\<Days, Hours, Milliseconds, Minutes, Seconds, Weeks>*
* **Target unit:** The desired unit after conversion.<br>*Enum\<Days, Hours, Milliseconds, Minutes, Seconds, Weeks>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Amount of current unit:** `days`
* **Current unit:** `days`
* **Target unit:** `minutes`

| days | **Output** |
| ----- | ----- |
| 12 | 17280.0 |

***

### Example 2: Null case

**Argument values:**

* **Amount of current unit:** `days`
* **Current unit:** `days`
* **Target unit:** `minutes`

| days | **Output** |
| ----- | ----- |
| *null* | *null* |

***
