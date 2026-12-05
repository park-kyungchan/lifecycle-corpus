---
title: "Configure Streaming Resources for Data Ingestion"
source_url: "https://community.palantir.com/t/1699"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1857253ea7a2e97295043553ecbdbc90833551f23934aa83b67f23d2523da042"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Configure Streaming Resources for Data Ingestion

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-31T03:35:33.406Z updated=2024-10-31T03:35:33.406Z -->

What is the best way to configure resources for a streaming ingestion? We currently have a Google pub/sub topic we are ingesting with very low data volume. Base on the calculations from the docs, it appears we are using ~8 streaming cores which feels a bit unnecessary and is increasing costs significantly. Note, this is for the raw ingest, not any downstream pipeline builder datasets.

How should I go about reducing the compute utilization for this ingest?
