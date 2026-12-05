---
title: "Unioning a Batch Dataset into a Streaming Pipeline"
source_url: "https://community.palantir.com/t/7124"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-08-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "74076cc37c663e30b0ebd162006ce9200a63534e6deef1323b6a126f7897a9eb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Unioning a Batch Dataset into a Streaming Pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-08-19T19:46:54.891Z updated=2026-08-19T19:46:54.891Z -->

I have a streaming pipeline with multiple input streaming datasets, and a single batch dataset which I would like to union together.

The streaming datasets are sourced from live data, while the single batch dataset is a set of dummy rows I update for testing the downstream datasets.

Currently I can only union together all input datasets if the batch dataset is configured to “stream” instead of “snapshot” mode. However, whenever the batch dataset is updated, the new rows are not added to the output stream.

Does the batch dataset need to be “append-only” similar to joins? Is there any other way to include this batch dataset unioned into the streaming datasets, or is it not currently supported?

Thanks
