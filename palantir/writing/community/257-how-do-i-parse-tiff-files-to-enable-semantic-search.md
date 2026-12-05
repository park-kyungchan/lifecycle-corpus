---
title: "How do I parse TIFF files to enable semantic search_"
source_url: "https://community.palantir.com/t/257"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "624c31be0d53e614c3f0b65a8a25ac649d9356d4734f997f3344362479dda899"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I parse TIFF files to enable semantic search_

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-22T09:18:11.180Z updated=2024-05-22T09:18:11.180Z -->

Hi,

I have a media set of TIFF files. I want to do OCR from one alphabet to latin alphabet, and then enable semantic search. How do I do that? Pipeline builder says that it can only handle PDFs but i dont want to take the files outside of foundry to change format. Any ideas on how do approach this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-22T12:13:34.735Z updated=2024-05-22T12:13:34.735Z -->

Hi,

This feature is available in Pipeline Builder using the Image Text Extraction expression on a column of media references.
