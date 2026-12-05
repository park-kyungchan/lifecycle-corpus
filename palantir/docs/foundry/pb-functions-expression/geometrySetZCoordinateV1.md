---
title: "Documentation | Pipeline Builder Expressions > Geometry set z-coordinate"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/geometrySetZCoordinateV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Geometry set z-coordinate

> Supported in: Batch, Faster, Streaming

Sets the z-coordinate of a geometry. If the geometry has an existing z-coordinate it will be overwritten.

**Expression categories:** Geospatial

## Declared arguments

* **Geometry:** Geometry.<br>*Expression\<Geometry>*
* **Z coordinate:** Z-coordinate.<br>*Expression\<Double>*

**Output type:** *Geometry*

## Examples

### Example 1: Base case

**Argument values:**

* **Geometry:** `geometry`
* **Z coordinate:** `zCoordinate`

| geometry | zCoordinate | **Output** |
| ----- | ----- | ----- |
| {"type":"Point","coordinates":\[1.0, 2.0]} | 1.0 | {"type":"Point","coordinates":\[1.0, 2.0, 1.0]} |
| {"type":"Point","coordinates":\[1.0, 2.0, 3.0]} | 1.0 | {"type":"Point","coordinates":\[1.0, 2.0, 1.0]} |

***

### Example 2: Null case

**Argument values:**

* **Geometry:** `geometry`
* **Z coordinate:** `zCoordinate`

| geometry | zCoordinate | **Output** |
| ----- | ----- | ----- |
| *null* | 0.0 | *null* |
| {"type":"Point","coordinates":\[1.0, 2.0]} | *null* | {"type":"Point","coordinates":\[1.0, 2.0]} |

***
