---
title: "Documentation | Pipeline Builder Expressions > Extract layout-aware content from image"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/imageLayoutAwareContentExtractionV2/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract layout-aware content from image

> Supported in: Batch, Faster

Extracts layout-aware content from an image. Returns structured blocks with bounding boxes, text content, and block types. Supports configurable output formats.

**Expression categories:** Media

## Declared arguments

* **Languages to detect:** Languages to detect in the image.<br>*Set\<Enum\<Afrikaans, Albanian, Amharic, Arabic, Armenian, Assamese, Azerbaijani, Azerbaijani - Cyrilic, Basque, Belarusian, and more ...>>*
* **Media reference:** The column containing media references to image files in a media set.<br>*Expression\<Media reference>*
* **Scripts to detect:** Scripts to detect in the image.<br>*Set\<Enum\<Arabic, Armenian, Bengali, Canadian Aboriginal, Cherokee, Cyrillic, Devanagari, Ethiopic, Fraktur, Georgian, and more ...>>*
* *optional* **Error handling:** Determines the behavior of the pipeline for inputs that fail to process.<br>*Enum\<FAIL, NULL>*
* *optional* **Output format:** The format of the extracted text content within blocks.<br>*Enum\<HTML, Markdown, Text, hOCR>*

**Output type:** *Array\<Struct\<block\_index:Integer, block\_id:String, block\_type:String, content:String, bounding\_box:String, languages:Array\<String>, confidence:Double>>*

## Examples

### Example 1: Base case

**Argument values:**

* **Languages to detect:** {`ENG`}
* **Media reference:** `mediaReference`
* **Scripts to detect:** {}
* **Error handling:** `FAIL_FAST`
* **Output format:** `TEXT`

| mediaReference | **Output** |
| ----- | ----- |
| {"mimeType":"image/png","reference":{"type":"mediaSetItem","mediaSetItem":{"mediaSetRid":"ri.mio.main.media-set.a", "mediaItemRid":"ri.mio.main.media-item.a"}}} | \[ {<br> **block\_id**: block-0,<br> **block\_index**: 0,<br> **block\_type**: Text,<br>&... |

***
