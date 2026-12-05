---
title: "How to make a lot of API Calls efficiently from a Transform in Foundry?"
source_url: "https://community.palantir.com/t/1788"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0e1dedaf9e884fcbd85a1486595f67ca05085b9488b8628aa068c8a82d530a7d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How to make a lot of API Calls efficiently from a Transform in Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-07T14:23:49.318Z updated=2024-11-07T14:23:49.318Z -->

I need to perform API Call from a transform (e.g. an External Transform).

I’m not sure what to use: `Spark-based` transforms or `lightweight`

But I’m also not sure which approach to take: `Threadpool`, `Processpool`, parallelisation via `rdd.mapPartition` or `rdd.map` or UDFs (different types of UDFs as well exist, …)

Is there any benchmark or example of very fast processing of API calls from Spark/transforms context around ?
