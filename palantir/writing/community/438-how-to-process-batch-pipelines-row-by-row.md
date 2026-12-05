---
title: "How to process batch pipelines row-by-row?"
source_url: "https://community.palantir.com/t/438"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5f95fc585af4ac4ed57d82b61e83a73a2989ee4c631aa87d705c9d8cee517523"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to process batch pipelines row-by-row?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-14T18:30:26.040Z updated=2024-06-14T19:42:47.020Z -->

We have an incremental batch pipeline and want input rows to be processed row-by-row since an update to the second row is dependent on the update on the first row, and so on. What’s the best way to do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-14T18:47:14.918Z updated=2024-06-14T18:47:14.918Z -->

It sounds like a streaming pipeline might be what you want here. If you need to keep it as an incremental batch pipeline you could also have a timestamp column that let’s you keep track of the ordering of when the rows came in and go from there.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-14T18:48:52.396Z updated=2024-06-14T18:48:52.396Z -->

If neither of those work feel free to give more details on what you’re trying to calculate
