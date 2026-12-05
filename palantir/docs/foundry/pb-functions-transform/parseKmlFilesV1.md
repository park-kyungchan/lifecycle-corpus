---
title: "Documentation | Pipeline Builder Transforms > Parse KML files into geometry lists"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/parseKmlFilesV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Parse KML files into geometry lists

> Supported in: Batch

Parses each raw KML file into a list of typed geometries.

**Transform categories**: File

## Declared arguments

* **Dataset:** Dataset of files to process.<br>*Files*
* *optional* **Include raw KML:** Flag indicating whether to include the raw KML file contents in the 'raw\_kml' output column. Set to false for large KML files to avoid materializing the full file as a row value, which can cause out-of-memory errors. When false, the 'raw\_kml' column will still exist for schema stability but its value will be null. Defaults to true.<br>*Literal\<Boolean>*
* *optional* **Should prepare:** Flag indicating whether to prepare the geometry for Ontology ingest after parsing. You should always prepare unless know that your input is invalid and still want to perform geospatial operations on it. Default to true.<br>*Literal\<Boolean>*
