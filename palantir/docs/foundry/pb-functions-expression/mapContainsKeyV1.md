---
title: "Documentation | Pipeline Builder Expressions > Map contains key"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/mapContainsKeyV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Map contains key

> Supported in: Batch, Faster, Streaming

Returns true if the map contains the key. Returns null if the map or the key is null.

**Expression categories:** Boolean, Map

## Declared arguments

* **Key:** Key to look for in the map.<br>*Expression\<K>*
* **Map:** Map expression.<br>*Expression\<Map\<K, AnyType>>*

**Type variable bounds:** *K accepts ComparableType*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Key:** \[ 1 ]
* **Map:** {<br> \[ 1 ] -> Foo,<br>}

**Output:** true

***

### Example 2: Base case

**Argument values:**

* **Key:** 2
* **Map:** {<br> 1 -> 10,<br> 2 -> 20,<br>}

**Output:** true

***

### Example 3: Base case

**Argument values:**

* **Key:** Foo
* **Map:** {<br> Bar -> World,<br> Foo -> Hello,<br>}

**Output:** true

***

### Example 4: Base case

**Argument values:**

* **Key:** Foo
* **Map:** {<br> Bar -> World,<br>}

**Output:** false

***

### Example 5: Null case

**Argument values:**

* **Key:** `key`
* **Map:** `map`

| map | key | **Output** |
| ----- | ----- | ----- |
| *null* | *null* | *null* |
| {<br> Foo -> Hello,<br>} | *null* | *null* |
| *null* | Foo | *null* |

***

### Example 6: Null case

**Argument values:**

* **Key:** `key`
* **Map:** `map`

| map | key | **Output** |
| ----- | ----- | ----- |
| {<br> Foo -> *null*,<br>} | Foo | true |

***
