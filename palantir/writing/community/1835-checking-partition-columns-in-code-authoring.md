---
title: "Checking partition columns in Code Authoring"
source_url: "https://community.palantir.com/t/1835"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "24f0533cc15832c27a2264af9c7f03453871352addac02486b60b9d97ccc655b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Checking partition columns in Code Authoring

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-11T17:51:14.477Z updated=2024-11-11T17:51:14.477Z -->

I have saved a dataset using the option `partition_cols=["my_col"]` in code repos.

In a different pipeline I am using that same dataset as input and I want to ensure that spark is recognizing that its reading a partitioned input, how can I do this?

I tried doing `in_rdd.dataframe().rdd.partitioner` but this is `None` so it seems wrong.

Thanks!
