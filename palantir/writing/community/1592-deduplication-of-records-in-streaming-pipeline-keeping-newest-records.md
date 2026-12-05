---
title: "Deduplication of records in streaming pipeline, keeping newest records"
source_url: "https://community.palantir.com/t/1592"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "aae590b7890c82c96eb69667367a7da1ea68bbc84661c22918b17c5800f8a937"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Deduplication of records in streaming pipeline, keeping newest records

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-21T12:37:18.122Z updated=2024-10-21T12:37:28.610Z -->

Hey, I have a streaming transform and I am piping it into an object type. The incoming rows might end up having duplicates amongst them so to avoid Primary Key issues I would like to deduplicate them and only keep the most recent row for each Primary Key.

I looked into using the “Time bounded drop duplicates” function but it only keeps the **oldest** record instead of the newest. I am looking into using a Window function instead but cannot find docs on the various window methods supported in streaming.

Could someone please provide the docs or suggest what the best approach for this would be?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-21T19:46:47.649Z updated=2024-10-21T19:46:47.649Z -->

OSV2 does this if you create a streaming backed object ([docs](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/#funnel-streaming-pipelines)). No need to do this in pipeline builder.
