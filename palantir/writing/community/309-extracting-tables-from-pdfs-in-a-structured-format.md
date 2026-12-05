---
title: "Extracting tables from PDFs in a structured format"
source_url: "https://community.palantir.com/t/309"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "84e9ef631cdc1e7a6a8021f0f50b5dd9cd2fe9eabeebaf5b6b851a720c0e338c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# Extracting tables from PDFs in a structured format

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-03T04:56:40.711Z updated=2024-07-04T11:22:59.784Z -->

Does anyone have code examples for using open source libraries to extract tables from PDFs, Word Docs into a structured dataset?

Alternatively, is there a good low-code way of doing this in PB (e.g. using LLM block to extract into a struct)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-03T11:45:01.408Z updated=2024-06-03T11:45:01.408Z -->

Have you tried the OCR support on Media Sets?

I’m not sure how well this does with tables, but Pipeline Builder supports this and it should be easy to test.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-03T14:01:17.350Z updated=2024-07-04T11:22:14.193Z -->

If your PDF was digitally-born, there are ways to consistently extract PDF data using PyPDF2.

Link to [PyPDF2](https://pypdf2.readthedocs.io/en/3.x/user/extract-text.html#digitally-born-vs-scanned-pdf-files)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-04T04:02:29.248Z updated=2024-06-04T04:02:29.248Z -->

Yep OCR should work well for extracting the text but specifically interested in keeping the same schema as the table in the PDF
