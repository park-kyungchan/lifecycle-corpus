---
title: "Documentation | Pipeline Builder Expressions > Value at min"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/valueAtMinV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Value at min

> Supported in: Batch

Returns the value from the row with the smallest ordering. Rows with a null ordering are ignored, so null is returned if every ordering is null. If several rows share the smallest ordering, the row selected is non-deterministic.

**Expression categories:** Aggregate

## Declared arguments

* **Ordering:** The expression whose smallest value selects the row.<br>*Expression\<ComparableType>*
* **Value:** The value returned from the selected row.<br>*Expression\<AnyType>*

**Output type:** *AnyType*

## Examples

### Example 1: Base case

**Argument values:**

* **Ordering:** `salary`
* **Value:** `name`

**Given input table:**

| name | salary |
| ----- | ----- |
| alice | 3000 |
| bob | 5000 |
| carol | 4000 |

**Outputs:** alice

***

### Example 2: Null case

**Argument values:**

* **Ordering:** `salary`
* **Value:** `name`

**Given input table:**

| name | salary |
| ----- | ----- |
| alice | *null* |
| bob | *null* |

**Outputs:** *null*

***

### Example 3: Null case

**Argument values:**

* **Ordering:** `salary`
* **Value:** `name`

**Given input table:**

| name | salary |
| ----- | ----- |
| alice | *null* |
| bob | 5000 |
| carol | 4000 |

**Outputs:** carol

***

### Example 4: Null case

**Argument values:**

* **Ordering:** `salary`
* **Value:** `name`

**Given input table:**

| name | salary |
| ----- | ----- |
| *null* | 3000 |
| bob | 5000 |

**Outputs:** *null*

***
