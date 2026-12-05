---
title: "Documentation | Pipeline Builder Expressions > Decode Geobuf as GeoJSON"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/geobufToGeometryExpressionV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Decode Geobuf as GeoJSON

> Supported in: Batch, Streaming

Decode Geobuf geometry as GeoJSON.

**Expression categories:** Geospatial

## Declared arguments

* **Expression:** Geobuf geometry to decode.<br>*Expression\<Geobuf>*

**Output type:** *Geometry*

## Examples

### Example 1: Base case

**Argument values:**

* **Expression:** `geobuf`

| geobuf | **Output** |
| ----- | ----- |
| MgwIABoIgKDCHoCKqDc= | {"type":"Point","coordinates": \[32.0, 58.0]} |
| *null* | *null* |
| MgwIABoIre7HRuzg7iY= | {"type":"Point","coordinates": \[-73.989015, 40.753206]} |

***
