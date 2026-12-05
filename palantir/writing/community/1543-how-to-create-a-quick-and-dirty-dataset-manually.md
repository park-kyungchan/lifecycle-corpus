---
title: "How to create a quick and dirty dataset manually?"
source_url: "https://community.palantir.com/t/1543"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1db6a4b2ed41cfe150f2988a15788c2b03d2439fd29c69f3abe6d2706d62027c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to create a quick and dirty dataset manually?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-15T11:40:39.881Z updated=2024-10-15T11:40:39.881Z -->

I want to create a quick and dirty dataset for testing purposes. For example, I perform API calls via Code Repository, by External Transforms and I want to check with a dummy input to see if that works well.

How can I create a quick and dirty dataset manually that I can consume downstream ?

I can just type the data in or copy paste it from an Excel for instance.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-15T11:44:05.475Z updated=2024-10-15T12:04:20.883Z -->

You can just type the data in Pipeline Builder ! You can even generate data with AIP !

Navigate in Pipeline Builder, click “Manually enter data”, then specify the columns you want and add the values (or paste into) in the cells.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9cd34969e45e7ae4d6243a1b4e1a9704648b4e81_2_599x500.png)image1220×1018 65.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9cd34969e45e7ae4d6243a1b4e1a9704648b4e81.png)

Create an output dataset, save and deploy !

![image](https://canada1.discourse-cdn.com/palantir/original/2X/c/c332b8ab98a7b8762ed32b2da19a7e981b04e6ff.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a1bc1aca1f1269ae7faa2c4c43b700eae0f5361f_2_433x500.png)image640×738 38.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a1bc1aca1f1269ae7faa2c4c43b700eae0f5361f.png)

https://www.palantir.com/docs/foundry/pipeline-builder/datasets-add/#manually-enter-data-in-pipeline-builder
