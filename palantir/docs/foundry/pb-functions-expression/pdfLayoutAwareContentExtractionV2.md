---
title: "Documentation | Pipeline Builder Expressions > Extract layout-aware content from PDF"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/pdfLayoutAwareContentExtractionV2/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Extract layout-aware content from PDF

> Supported in: Batch, Faster

Extracts layout-aware content from PDF pages. Returns structured blocks with bounding boxes, text content, and block types. Supports configurable OCR modes and output formats.

**Expression categories:** Media

## Declared arguments

* **Languages to detect:** Languages to detect in the PDF.<br>*Set\<Enum\<Afrikaans, Albanian, Amharic, Arabic, Armenian, Assamese, Azerbaijani, Azerbaijani - Cyrilic, Basque, Belarusian, and more ...>>*
* **Media reference:** The column containing media references to PDF files in a media set.<br>*Expression\<Media reference>*
* **Scripts to detect:** Scripts to detect in the PDF.<br>*Set\<Enum\<Arabic, Armenian, Bengali, Canadian Aboriginal, Cherokee, Cyrillic, Devanagari, Ethiopic, Fraktur, Georgian, and more ...>>*
* *optional* **End page:** The end of the page range (inclusive). If no value is provided, it will default to the last page.<br>*Expression\<Integer>*
* *optional* **Error handling:** Determines the behavior of the pipeline for inputs that fail to process.<br>*Enum\<FAIL, NULL>*
* *optional* **Extract method:** Choose how text is extracted. Conditional scan uses best-effort detection to scan pages with little or no digital text. Digital text extracts embedded digital text. Full-page scan scans every page.<br>*Enum\<Conditional Scan, Digital Text, Full-page Scan>*
* *optional* **Output format:** The format of the extracted text content within blocks.<br>*Enum\<HTML, Markdown, Text, hOCR>*
* *optional* **Start page:** The start of the page range. If no value is provided, it will default to the first page.<br>*Expression\<Integer>*

**Output type:** *Array\<Array\<Struct\<block\_index:Integer, block\_id:String, page:Integer, block\_type:String, content:String, bounding\_box:String, languages:Array\<String>, confidence:Double>>>*

## Examples

### Example 1: Base case

**Argument values:**

* **Languages to detect:** {`ENG`}
* **Media reference:** `mediaReference`
* **Scripts to detect:** {}
* **End page:** `End Page`
* **Error handling:** `FAIL_FAST`
* **Extract method:** `AUTO`
* **Output format:** `TEXT`
* **Start page:** `Start Page`

| mediaReference | **Output** |
| ----- | ----- |
| {"mimeType":"application/pdf","reference":{"type":"mediaSetItem","mediaSetItem":{"mediaSetRid":"ri.mio.main.media-set.a", "mediaItemRid":"ri.mio.main.media-item.a"}}} | \[ \[ {<br> **block\_id**: block-0,<br> **block\_index**: 0,<br> **block\_type**: Text,<br>&... ] |

***
