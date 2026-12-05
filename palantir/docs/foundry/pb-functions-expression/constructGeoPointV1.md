---
title: "Documentation | Pipeline Builder Expressions > Create GeoPoint"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/constructGeoPointV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create GeoPoint

> Supported in: Batch, Faster, Streaming

Creates a GeoPoint column from a latitude and longitude column. Validates that the latitude parameter is between -90 and 90, inclusive, and that the longitude parameter is between -180 and 180, inclusive; if not, returns a null value.

**Expression categories:** Geospatial

## Declared arguments

* **Latitude:** Latitude column.<br>*Expression\<Double>*
* **Longitude:** Longitude column.<br>*Expression\<Double>*

**Output type:** *GeoPoint*

## Examples

### Example 1: Base case

**Argument values:**

* **Latitude:** `lat`
* **Longitude:** `lon`

| lat | lon | **Output** |
| ----- | ----- | ----- |
| 32.0 | 58.0 | {<br> latitude -> 32.0,<br> longitude -> 58.0,<br>} |
| 320.0 | 58.0 | *null* |

***

### Example 2: Null case

**Argument values:**

* **Latitude:** `lat`
* **Longitude:** `lon`

| lat | lon | **Output** |
| ----- | ----- | ----- |
| *null* | *null* | *null* |
| *null* | 58.0 | *null* |
| 32.0 | *null* | *null* |
| NaN | 30.0 | *null* |

***
