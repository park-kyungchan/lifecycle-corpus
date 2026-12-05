---
title: "Documentation | Pipeline Builder Expressions > Add or update map"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/addOrUpdateMapEntryV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Add or update map

> Supported in: Batch, Streaming

Updates a value by key in a map or adds new key value pair.

**Expression categories:** Map

## Declared arguments

* **Expression:** Expression to set as value for the key.<br>*Expression\<V>*
* **Key:** Key to add or update.<br>*Expression\<K>*
* **Map:** Map expression.<br>*Expression\<Map\<K, V>>*

**Type variable bounds:** *K accepts AnyType*, *V accepts AnyType*

**Output type:** *Map\<K, V>*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** 4
* **Key:** k
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| {<br> a -> 1,<br> b -> 2,<br>} | {<br> a -> 1,<br> b -> 2,<br> k -> 4,<br>} |

***

### Example 2: Base case

**Argument values:**

* **Expression:** 4
* **Key:** k
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| {<br> a -> 1,<br> b -> 2,<br> k -> 2,<br>} | {<br> a -> 1,<br> b -> 2,<br> k -> 4,<br>} |
| {<br> a -> 1,<br> b -> 2,<br>} | {<br> a -> 1,<br> b -> 2,<br> k -> 4,<br>} |

***

### Example 3: Base case

**Argument values:**

* **Expression:** 4
* **Key:** k
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| {<br> a -> 1,<br> b -> 2,<br> k -> 2,<br>} | {<br> a -> 1,<br> b -> 2,<br> k -> 4,<br>} |

***

### Example 4: Null case (ANSI mode off)

**Argument values:**

* **Expression:** 4
* **Key:** *null*
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| {<br> a -> 1,<br>} | {<br> a -> 1,<br>} |

***

### Example 5: Null case (ANSI mode on)

**Argument values:**

* **Expression:** 4
* **Key:** *null*
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| {<br> a -> 1,<br>} | *null* |

***

### Example 6: Null case

**Argument values:**

* **Expression:** 4
* **Key:** k
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| *null* | *null* |

***

### Example 7: Null case

**Argument values:**

* **Expression:** *null*
* **Key:** k
* **Map:** `map_col`

| map\_col | **Output** |
| ----- | ----- |
| {<br> a -> 1,<br>} | {<br> a -> 1,<br> k -> *null*,<br>} |

***
