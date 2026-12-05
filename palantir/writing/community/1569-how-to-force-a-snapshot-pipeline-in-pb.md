---
title: "How to force a snapshot pipeline in PB?"
source_url: "https://community.palantir.com/t/1569"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e1bee3e5681890d780f418554573058a41337db0b59d4596f2f195f851905037"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to force a snapshot pipeline in PB?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-17T15:01:27.384Z updated=2024-10-17T15:01:27.384Z -->

the [docs](https://www.palantir.com/docs/foundry/transforms-python/incremental-reference/#:~:text=If%20you%20begin%20to%20see%20progressive%20slowness%20in%20your%20incremental%20transform%2C%20we%20recommend%20running%20a%20SNAPSHOT%20build%20on%20your%20incremental%20input%20datasets) recommend snapshotting your incremental pipelines every now and then; is there support in PB to force a snapshot build in an incremental pipeline? do you just:

- change the write mode to snapshot

- deploy

- change the write mode back

?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-17T15:04:11.346Z updated=2024-10-17T15:04:11.346Z -->

Hey, the correct way to do this is to change your input read mode to snapshot with the default write mode (this will cause the build to read the entire input dataset and output a snapshot transaction). If you only change the write mode, your output dataset will be overwritten with only your incremental changes.
