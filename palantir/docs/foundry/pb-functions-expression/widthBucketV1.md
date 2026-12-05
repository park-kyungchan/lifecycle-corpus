---
title: "Documentation | Pipeline Builder Expressions > Width bucket"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/widthBucketV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Width bucket

> Supported in: Batch, Faster, Streaming

Splits the range from the minimum to the maximum value into a number of equal-width buckets and returns the 1-based bucket a value falls in. Returns 0 for a value before the range and the number of buckets plus one for a value after it. If the minimum is greater than the maximum, the buckets are numbered from the minimum down. Returns null if the number of buckets is not positive or is the maximum long, if the bounds are equal or not finite, or if the value is not a number.

**Expression categories:** Numeric

## Declared arguments

* **Expression:** Number to find the bucket of.<br>*Expression\<Numeric>*
* **Maximum value:** End of the bucketed range.<br>*Expression\<Numeric>*
* **Minimum value:** Start of the bucketed range.<br>*Expression\<Numeric>*
* **Number of buckets:** Number of buckets to split the range into.<br>*Expression\<Byte | Integer | Long | Short>*

**Output type:** *Long*

## Examples

### Example 1: Base case

**Description:** The second value is before the range and the third after it. The fourth range runs down from its minimum.

**Argument values:**

* **Expression:** `value`
* **Maximum value:** `max`
* **Minimum value:** `min`
* **Number of buckets:** `buckets`

| value | min | max | buckets | **Output** |
| ----- | ----- | ----- | ----- | ----- |
| 5.3 | 0.2 | 10.6 | 5 | 3 |
| -2.1 | 1.3 | 3.4 | 3 | 0 |
| 8.1 | 0.0 | 5.7 | 4 | 5 |
| 4.0 | 10.0 | 0.0 | 5 | 4 |

***

### Example 2: Null case

**Argument values:**

* **Expression:** `value`
* **Maximum value:** `max`
* **Minimum value:** `min`
* **Number of buckets:** `buckets`

| value | min | max | buckets | **Output** |
| ----- | ----- | ----- | ----- | ----- |
| *null* | 0.0 | 10.0 | 5 | *null* |
| 5.0 | *null* | 10.0 | 5 | *null* |
| 5.0 | 0.0 | *null* | 5 | *null* |
| 5.0 | 0.0 | 10.0 | *null* | *null* |

***
