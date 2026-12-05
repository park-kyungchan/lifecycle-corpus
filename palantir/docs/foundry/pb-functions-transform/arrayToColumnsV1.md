---
title: "Documentation | Pipeline Builder Transforms > Array elements to columns"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/arrayToColumnsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Array elements to columns

> Supported in: Batch, Faster

Extracts elements from an array into columns.

**Transform categories**: Array

## Declared arguments

* **Array:** The array to extract columns from.<br>*Expression\<Array\<AnyType>>*
* **Columns to extract:** List of columns names.<br>*List\<Literal\<String>>*
* **Dataset:** Dataset to drop columns from.<br>*Table*

## Examples

### Example 1: Base case

**Argument values:**

* **Array:** `stats`
* **Columns to extract:** \[miles, id]
* **Dataset:** ri.foundry.main.dataset.a

**Input:**

| stats |
| ----- |
| \[ 1000, 2 ] |

**Output:**

| miles | id | stats |
| ----- | ----- | ----- |
| 1000 | 2 | \[ 1000, 2 ] |

***

### Example 2: Base case

**Argument values:**

* **Array:** `stats`
* **Columns to extract:** \[miles, id]
* **Dataset:** ri.foundry.main.dataset.a

**Input:**

| stats |
| ----- |
| \[ 1000, 2, 10 ] |
| \[ 2000 ] |

**Output:**

| miles | id | stats |
| ----- | ----- | ----- |
| 1000 | 2 | \[ 1000, 2, 10 ] |
| 2000 | *null* | \[ 2000 ] |

***

### Example 3: Base case

**Argument values:**

* **Array:** `stats`
* **Columns to extract:** \[miles, id]
* **Dataset:** ri.foundry.main.dataset.a

**Input:**

| stats | miles |
| ----- | ----- |
| \[ 1000, 2 ] | 30 |

**Output:**

| miles | id | stats |
| ----- | ----- | ----- |
| 1000 | 2 | \[ 1000, 2 ] |

***

### Example 4: Base case

**Argument values:**

* **Array:** `stats`
* **Columns to extract:** \[miles, id]
* **Dataset:** ri.foundry.main.dataset.a

**Input:**

| stats | miles |
| ----- | ----- |
| \[ 1000, 2 ] | test\_string |

**Output:**

| miles | id | stats |
| ----- | ----- | ----- |
| 1000 | 2 | \[ 1000, 2 ] |

***

### Example 5: Null case

**Argument values:**

* **Array:** `stats`
* **Columns to extract:** \[miles, id]
* **Dataset:** ri.foundry.main.dataset.a

**Input:**

| stats |
| ----- |
| \[ *null*, *null* ] |
| *null* |

**Output:**

| miles | id | stats |
| ----- | ----- | ----- |
| *null* | *null* | \[ *null*, *null* ] |
| *null* | *null* | *null* |

***
