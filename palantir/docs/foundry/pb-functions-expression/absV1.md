---
title: "Documentation | Pipeline Builder Expressions > Absolute value"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/absV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Absolute value

> Supported in: Batch, Faster, Streaming

Returns the absolute value.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Compute absolute value of this expression.<br>*Expression\<T>*

**Type variable bounds:** *T accepts Numeric*

**Output type:** *T*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `numeric_column`

| numeric\_column | **Output** |
| ----- | ----- |
| 0.0 | 0.0 |
| 1.1 | 1.1 |
| -1.1 | 1.1 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `numeric_column`

| numeric\_column | **Output** |
| ----- | ----- |
| *null* | *null* |

***

### Example 3: Edge case (ANSI mode on)

**Argument values:**

* **Expression:** `numeric_column`

| numeric\_column | **Output** |
| ----- | ----- |
| -2147483648 | *null* |

***
