---
title: "Documentation | Pipeline Builder Expressions > String contains"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/stringContainsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# String contains

> Supported in: Batch, Faster, Streaming

**Expression categories:** Boolean, String

## Declared arguments

* **Expression:** Expression to compare.<br>*Expression\<String>*
* **Ignore case:** Boolean to decide if comparison should be case-sensitive or not.<br>*Literal\<Boolean>*
* **Value:** Value to compare against.<br>*Expression\<String>*

**Output type:** *Boolean*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** ... Hello world
* **Ignore case:** false
* **Value:** hello

**Output:** false

***

### Example 2: Base case

**Argument values:**

* **Expression:** ... Hello world
* **Ignore case:** false
* **Value:** Hello

**Output:** true

***

### Example 3: Base case

**Argument values:**

* **Expression:** ... Hello world
* **Ignore case:** true
* **Value:** hello

**Output:** true

***

### Example 4: Null case (ANSI mode on)

**Argument values:**

* **Expression:** `expression`
* **Ignore case:** false
* **Value:** `value`

| expression | value | **Output** |
| ----- | ----- | ----- |
| *null* | Hello | *null* |
| hello world | *null* | *null* |
| *null* | *null* | *null* |

***

### Example 5: Null case (ANSI mode off)

**Argument values:**

* **Expression:** `expression`
* **Ignore case:** false
* **Value:** `value`

| expression | value | **Output** |
| ----- | ----- | ----- |
| *null* | Hello | false |
| hello world | *null* | false |
| *null* | *null* | false |

***
