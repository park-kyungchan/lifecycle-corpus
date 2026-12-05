---
title: "Documentation | Pipeline Builder Expressions > Drop struct fields"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/dropStructFieldsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Drop struct fields

> Supported in: Batch, Faster

Removes fields from a struct, in order. Removing a field the struct does not have leaves it unchanged.

**Expression categories:** Struct

## Declared arguments

* **Locators:** The fields to remove. Locate inner fields with multiple entries like \['author', 'email'].<br>*List\<StructLocator>*
* **Struct:** The struct to remove fields from.<br>*Expression\<Struct>*

**Output type:** *Struct*

## Examples

### Example 1: Base case

**Argument values:**

* **Locators:** \[number]
* **Struct:** `flight`

| flight | **Output** |
| ----- | ----- |
| {<br> **airline**: {<br> **id**: BA,<br> **name**: British Airways,<br>},<br> **number**: 117,<br>} | {<br> **airline**: {<br> **id**: BA,<br> **name**: British Airways,<br>},<br>} |

***

### Example 2: Base case

**Argument values:**

* **Locators:** \[number, airline.name]
* **Struct:** `flight`

| flight | **Output** |
| ----- | ----- |
| {<br> **airline**: {<br> **id**: BA,<br> **name**: British Airways,<br>},<br> **number**: 117,<br>} | {<br> **airline**: {<br> **id**: BA,<br>},<br>} |

***

### Example 3: Base case

**Argument values:**

* **Locators:** \[airline.name]
* **Struct:** `flight`

| flight | **Output** |
| ----- | ----- |
| {<br> **airline**: {<br> **id**: BA,<br> **name**: British Airways,<br>},<br> **number**: 117,<br>} | {<br> **airline**: {<br> **id**: BA,<br>},<br> **number**: 117,<br>} |

***

### Example 4: Null case

**Argument values:**

* **Locators:** \[airline.name]
* **Struct:** `flight`

| flight | **Output** |
| ----- | ----- |
| *null* | *null* |
| {<br> **airline**: *null*,<br> **number**: 117,<br>} | {<br> **airline**: *null*,<br> **number**: 117,<br>} |

***

### Example 5: Edge case

**Argument values:**

* **Locators:** \[gate]
* **Struct:** `flight`

| flight | **Output** |
| ----- | ----- |
| {<br> **airline**: {<br> **id**: BA,<br> **name**: British Airways,<br>},<br> **number**: 117,<br>} | {<br> **airline**: {<br> **id**: BA,<br> **name**: British Airways,<br>},<br> **number**: 117,<br>} |

***
