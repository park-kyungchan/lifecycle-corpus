---
title: "KNN Join in Pipeline Builder using Embeddings Cosine Similarity"
source_url: "https://community.palantir.com/t/2608"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c16a7fe2a8a5b672dae95e88172a8e912415c532b504f39ebf8584c09316973a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# KNN Join in Pipeline Builder using Embeddings Cosine Similarity

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-21T22:27:14.734Z updated=2025-01-21T22:27:14.734Z -->

Is it possible to do a KNN join in pipeline builder using cosine similarity of two embeddings (in two tables)? I essentially want to replicate KNN with Levenshtein distance, but with embedding cosine similarity.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-21T22:31:40.140Z updated=2025-01-21T22:57:47.583Z -->

Hey @user currently, Pipeline Builder does not support KNN joins using cosine similarity out of the box. However, this is actively being worked upon and we can update this thread when it’s ready for use! You can also manually use the transforms already available in Pipeline Builder to do cosine similarity:

Sample pipeline with screenshots (shoutout to @user for the example!)

[![Screenshot 2025-01-21 at 5.54.01 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5c91a24dba62f7f3c99be3e9ac664ea259f0149a_2_690x195.png)Screenshot 2025-01-21 at 5.54.01 PM2108×596 36.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5c91a24dba62f7f3c99be3e9ac664ea259f0149a.png)

First make sure to do the text to embeddings on the two columns in question

[![Screenshot 2025-01-21 at 5.54.14 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8ed3ad9b1f38a76394dcf4b4df4f9c45f3a8d59e_2_690x388.png)Screenshot 2025-01-21 at 5.54.14 PM2044×1152 229 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8ed3ad9b1f38a76394dcf4b4df4f9c45f3a8d59e.png)

Cross join the two datasets

[![Screenshot 2025-01-21 at 5.54.31 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c92bc02f98a4e54888d6c9a40a22ca0a6ef4675c_2_690x350.png)Screenshot 2025-01-21 at 5.54.31 PM2242×1138 234 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c92bc02f98a4e54888d6c9a40a22ca0a6ef4675c.png)

Cosine similarity logic:

[![Screenshot 2025-01-21 at 5.55.11 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b5873b9856ad590311394fffecf927c55f02dfe3_2_690x443.png)Screenshot 2025-01-21 at 5.55.11 PM2252×1448 382 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b5873b9856ad590311394fffecf927c55f02dfe3.png)

[![Screenshot 2025-01-21 at 5.55.22 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a2328fdb07c350abd2c1a23cfcc417c49333582b_2_690x151.png)Screenshot 2025-01-21 at 5.55.22 PM2262×498 50.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a2328fdb07c350abd2c1a23cfcc417c49333582b.png)
