---
title: "Documentation | Pipeline Builder Expressions > Image to embeddings"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/imageToEmbeddingsV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Image to embeddings

> Supported in: Batch

Converts images into embeddings using the provided model.

**Expression categories:** Media

## Declared arguments

* **Media reference:** Column containing media references (images) to convert to embeddings.<br>*Expression\<Media reference>*
* **Model:** The embedding model to use for the conversion. Must support vision capabilities.<br>*Model*
* *optional* **Output mode:** Choose between simply returning the output or returning a struct, containing either the output in a field named 'ok', or any errors in a field named 'errors'.<br>*Enum\<Simple, With errors>*

**Output type:** *Embedded vector*

## Examples

### Example 1: Base case

**Description:** Example embeddings for an image.

**Argument values:**

* **Media reference:** `mediaRef`
* **Model:** <br>googleSiglip2Embedding(<br><br>)
* **Output mode:** *null*

| mediaRef | **Output** |
| ----- | ----- |
| {<br>  "mimeType": "image/jpeg",<br>  "reference": {<br> "type": "mediaSetViewItem",<br> "... | embeddings-result |

***

### Example 2: Null case

**Description:** Null input should have a null output.

**Argument values:**

* **Media reference:** `mediaRef`
* **Model:** <br>googleSiglip2Embedding(<br><br>)
* **Output mode:** *null*

| mediaRef | **Output** |
| ----- | ----- |
| *null* | *null* |

***
