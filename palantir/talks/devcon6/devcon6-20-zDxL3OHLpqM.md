---
event: devcon6
index: 20
video_id: zDxL3OHLpqM
title: "Feature Release: Text Extract in AIP Workflow Optimization"
url: https://www.youtube.com/watch?v=zDxL3OHLpqM
duration: 0:44
session_type: feature-release
speakers:
  - name: Christian
    role: Palantir
products: [AIP Logic, AIP]
organizations: []
summary: Christian demonstrates the new native PDF extraction block in AIP Logic. The demo sets start and end pages to extract only the first page, shows raw text and markdown extraction, and shows a layout-preserving mode that splits each page into image blocks, text blocks and tables with bounding boxes, language data and reading order. This lets downstream LLMs consume unstructured data with better context.
keywords: [aip logic, pdf extraction, text extract, markdown, layout, bounding boxes, reading order, unstructured data, llm, tables]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-20-zDxL3OHLpqM.md
corrections: 1
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: Text Extract in AIP Workflow Optimization

## TL;DR
- AIP Logic has a new native PDF extraction block.
- Users can set a start page and end page to extract only selected pages.
- Output can be raw text or markdown that preserves layout and structure.
- A preserve-layout mode breaks each page into image blocks, text blocks and tables with bounding boxes, language data and reading order.
- This helps downstream LLMs consume unstructured data in a more contextually relevant manner.

## Outline
1. [00:00-00:08] Introduction
2. [00:06-00:25] Page range, raw text and markdown extraction
3. [00:25-00:44] Layout and structure extraction

## Transcript
### [00:00-00:25] Page range, raw text and markdown extraction

[00:00] **Christian:** Hi, my name is Christian, and today I'm going to demonstrate how to use AIP Logic's new native PDF extraction block. Here, I'm setting the start page and the end page to extract the contents only of the first page. As you can see, we extract raw text, but we can also extract in markdown, which preserves the layout and structure of the PDF. If the PDF contains markdown, it will reflect this in the extraction.

### [00:25-00:44] Layout and structure extraction

[00:25] **Christian:** We can also preserve layout and structure, which breaks each page into image blocks, text blocks, and tables with bounding boxes, language data, and reading order, which allows downstream LLMs to consume unstructured data in a far more contextually relevant manner.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Feature | Native PDF extraction block in AIP Logic | 00:03 |
| Output modes | Raw text; markdown; layout-and-structure with bounding boxes, language data, reading order | 00:11 |
| Page control | Start page and end page | 00:06 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:03 | AIP logic | AIP Logic | high | Canonical product name |
