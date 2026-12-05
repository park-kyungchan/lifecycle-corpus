---
title: "How do I trigger a snapshot when using changelog write mode in pipeline builder?"
source_url: "https://community.palantir.com/t/1680"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "97a4663d769ba49c594012f66ade5306d9f8d5a419e8e7e96c54be13e2245bc8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I trigger a snapshot when using changelog write mode in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-29T23:06:50.655Z updated=2024-10-29T23:06:50.655Z -->

I’m using the changelog write mode for an output in pipeline builder and need to trigger a snapshot transaction on this.

The documentation says snapshotting is possible but I’m not able to figure out how to do it in the Pipeline Builder UI: https://www.palantir.com/docs/foundry/building-pipelines/maintaining-incremental-performance/#changelog-datasets

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T11:18:49.914Z updated=2024-10-30T11:18:49.914Z -->

> Pipeline

Can you change the output mode to `default` for one build (it should snapshot output) then change it back to changelog?
