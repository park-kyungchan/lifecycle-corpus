---
title: "Documentation | Pipeline Builder Expressions > Calculate haversine distance"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/haversineV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Calculate haversine distance

> Supported in: Batch, Faster, Streaming

Calculates the haversine distance between two latitude and longitude point pairs in meters.

**Expression categories:** Geospatial

## Declared arguments

* **Point a:** Longitude and latitude for point b.<br>*Expression\<GeoPoint>*
* **Point b:** Longitude and latitude for point a.<br>*Expression\<GeoPoint>*

**Output type:** *Double*

## Examples

### Example 1: Base case

**Argument values:**

* **Point a:** `point_a`
* **Point b:** `point_b`

| point\_a | point\_b | **Output** |
| ----- | ----- | ----- |
| {<br> **latitude**: 41.507483,<br> **longitude**: -99.436554,<br>} | {<br> **latitude**: 38.504048,<br> **longitude**: -98.315949,<br>} | 347328.82778977347 |
| {<br> **latitude**: 22.308919,<br> **longitude**: 113.914603,<br>} | {<br> **latitude**: -33.946111,<br> **longitude**: 151.177222,<br>} | 7393894.00134442 |

***
