---
title: "Documentation | Pipeline Builder Expressions > Extract text from images (using OCR)"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/imageOcrV2/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract text from images (using OCR)

> Supported in: Batch, Faster

Extracts text from an image with configurable output formats.

**Expression categories:** Media

## Declared arguments

* **Languages to detect:** Languages to detect in the input files.<br>*Set\<Enum\<Afrikaans, Albanian, Amharic, Arabic, Armenian, Assamese, Azerbaijani, Azerbaijani - Cyrilic, Basque, Belarusian, and more ...>>*
* **Media reference:** The column containing media references to image files in a media set.<br>*Expression\<Media reference>*
* **Scripts to detect:** Scripts to detect in the input files.<br>*Set\<Enum\<Arabic, Armenian, Bengali, Canadian Aboriginal, Cherokee, Cyrillic, Devanagari, Ethiopic, Fraktur, Georgian, and more ...>>*
* *optional* **Error handling:** Determines the behavior of the pipeline for inputs that fail to process.<br>*Enum\<FAIL, NULL>*
* *optional* **Output format:** The format of the extracted text output.<br>*Enum\<HTML, Markdown, Text, hOCR>*

**Output type:** *String*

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
| {"mimeType":"image/png","reference":{"type":"mediaSetItem","mediaSetItem":{"mediaSetRid":"ri.mio.main.media-set.a", "mediaItemRid":"ri.mio.main.media-item.a"}}} | This text came from the image in the media set. |

***
