---
title: "Extract Text from PDF in Pipeline Builder"
source_url: "https://community.palantir.com/t/760"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bcd1b53c7f95dab58e7672bd52ce82eb86eff078a874d930ea235485b4945ca2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Extract Text from PDF in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-18T14:13:53.880Z updated=2024-07-18T14:13:53.880Z -->

Is the PDF Text Extraction board backed by GPT? If so, does it also work with self-hosted models?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-18T14:36:53.896Z updated=2024-07-18T14:36:53.896Z -->

Hi, the PDF text extraction board is not backed by GPT. It is backed by text extraction models that are specialized at reading and parsing PDFs. You cannot use self-hosted models for the PDF parsing. If you want to use self-hosted models, you can import a UDF that uses the model directly into your pipeline.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-18T17:33:37.138Z updated=2024-07-18T17:33:37.138Z -->

Thank you! What model is it exactly that the board uses?
