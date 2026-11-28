# Feature Release: Text Extract in AIP Workflow Optimization | DevCon 6

- **Event**: `devcon6` (#20)
- **URL**: https://www.youtube.com/watch?v=zDxL3OHLpqM
- **Duration**: `0:44` (`44`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=4093`, `output_tokens=275`)

---

- [00:00] Hi, my name is Christian, and today I'm going to demonstrate how to use- [00:03] AIP logic's new native PDF extraction block.
- [00:06] Here, I'm setting the start page and the end page- [00:08] to extract the contents only of the first page.
- [00:11] As you can see, we extract raw text,
- [00:14] but we can also extract in markdown,
- [00:16] which preserves the layout and structure of the PDF.
- [00:20] If the PDF contains markdown,
- [00:23] it will reflect this in the extraction.
- [00:25] We can also preserve layout and structure,
- [00:28] which breaks each page into image, blocks, text blocks,
- [00:31] and tables with bounding boxes,
- [00:33] language data, and reading order,
- [00:35] which allows downstream LLMs to consume unstructured data- [00:39] in a far more contextually relevant manner.
