---
title: "How to use Pipeline Builder to \"clean\" your PDF text"
source_url: "https://community.palantir.com/t/582"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f66de0b7a567d8e30e08e3c4269bbc6adbb4796db6b118569c0e7e55e5e4c696"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to use Pipeline Builder to "clean" your PDF text

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-01T07:39:51.088Z updated=2024-07-01T07:39:51.088Z -->

Hi everyone,

I am looking to this community to ask for your best practices and any hacky techniques you might have developed along the way to use Pipeline Builder to “clean” your text data extracted from PDFs.

For instance, removing header and footer text from PDFs, removing ad text or page numbers, etc.

One can also write a custom code for this but I am looking for a way to do this in Pipeline Builder such that users can rapidly build their analysis workflow using PDF texts!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-16T14:40:22.280Z updated=2024-07-16T14:40:22.280Z -->

Hi [user],

Builder now has a feature where you can use LLMs directly in the pipeline which might help alongside the “extract from PDF” expression (https://www.palantir.com/docs/foundry/pb-functions-expression/pdfTextExtractionV1/)

Given that proper parsing of the PDF properly is almost like an art I would suggest splitting the work into two chunks: Data Science and Analytics. In the Data Science approach, you can leverage great work and research done on OCR/PDF parsing and a few great open-source Python libraries. Below you can find a link to a great post on how to use PyMuPDF library amongst others.

Once that processing happened this can be provided as Page chunks or any sort of chunks to a Analytics user that can leverage Builder to extract true value of that data.

Of course,  here I am assuming that the PDF data is based on a handful of PDF templates.

The combination of Code Repositories + Pipeline Builder can be quite powerful in this type of workflow. I’ve used successfully in the past and I can attest.

Good luck!

Cheers,

JP

https://medium.com/@hussainshahbazkhawaja/paper-implementation-header-and-footer-extraction-by-page-association-3a499b2552ae
