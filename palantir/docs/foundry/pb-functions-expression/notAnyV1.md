---
title: "Documentation | Pipeline Builder Expressions > Not any"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/notAnyV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Not any

> Supported in: Batch, Streaming

Returns true only if none of the conditions hold. Treats nulls as false with ANSI mode off, propagates nulls otherwise.

**Expression categories:** Boolean

## Declared arguments

* **Conditions:** List of conditions from which the output is calculated.<br>*List\<Expression\<Boolean>>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Conditions:** \[`left_boolean`, `right_boolean`]

| left\_boolean | right\_boolean | **Output** |
| ----- | ----- | ----- |
| true | true | false |
| true | false | false |
| false | true | false |
| false | false | true |

***

### Example 2: Null case (ANSI mode on)

**Argument values:**

* **Conditions:** \[`left_boolean`, `right_boolean`]

| left\_boolean | right\_boolean | **Output** |
| ----- | ----- | ----- |
| *null* | true | false |
| true | *null* | false |
| *null* | false | *null* |
| false | *null* | *null* |
| *null* | *null* | *null* |

***

### Example 3: Null case (ANSI mode off)

**Argument values:**

* **Conditions:** \[`left_boolean`, `right_boolean`]

| left\_boolean | right\_boolean | **Output** |
| ----- | ----- | ----- |
| *null* | true | false |
| true | *null* | false |
| *null* | false | true |
| false | *null* | true |
| *null* | *null* | true |

***
