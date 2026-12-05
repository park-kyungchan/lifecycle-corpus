---
title: "Documentation | Pipeline Builder Expressions > Ends with"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/endsWithV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Ends with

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

* **Expression:** Hello World
* **Ignore case:** false
* **Value:** world

**Output:** false

***

### Example 2: Base case

**Argument values:**

* **Expression:** Hello World
* **Ignore case:** false
* **Value:** World

**Output:** true

***

### Example 3: Base case

**Argument values:**

* **Expression:** Hello World
* **Ignore case:** true
* **Value:** world

**Output:** true

***

### Example 4: Null case (ANSI mode off)

**Argument values:**

* **Expression:** *null*
* **Ignore case:** false
* **Value:** *null*

**Output:** false

***

### Example 5: Null case (ANSI mode on)

**Argument values:**

* **Expression:** *null*
* **Ignore case:** false
* **Value:** *null*

**Output:** *null*

***

### Example 6: Null case (ANSI mode on)

**Argument values:**

* **Expression:** *null*
* **Ignore case:** false
* **Value:** World

**Output:** *null*

***

### Example 7: Null case (ANSI mode on)

**Argument values:**

* **Expression:** Hello World
* **Ignore case:** false
* **Value:** *null*

**Output:** *null*

***

### Example 8: Null case (ANSI mode off)

**Argument values:**

* **Expression:** *null*
* **Ignore case:** false
* **Value:** World

**Output:** false

***

### Example 9: Null case (ANSI mode off)

**Argument values:**

* **Expression:** Hello World
* **Ignore case:** false
* **Value:** *null*

**Output:** false

***
