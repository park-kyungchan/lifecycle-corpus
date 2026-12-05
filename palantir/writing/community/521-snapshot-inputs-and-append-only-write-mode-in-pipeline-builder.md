---
title: "Snapshot inputs and append-only write mode in pipeline builder"
source_url: "https://community.palantir.com/t/521"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e9321009d104f602e1b3ad258dceb301aaf85430c9038289ea639466c992aa62"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Snapshot inputs and append-only write mode in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-25T17:19:29.339Z updated=2024-06-25T17:19:29.339Z -->

I have a pipeline with an input that is updated as a snapshot and an output whose write mode is append-only. How does the output behave in this scenario? Is it still incremental?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-25T21:32:10.650Z updated=2024-06-25T21:32:10.650Z -->

The build is not considered incremental since it will re-read all the input data each time it runs. However, the way it’s stored into the output can be then used in an incremental way.
