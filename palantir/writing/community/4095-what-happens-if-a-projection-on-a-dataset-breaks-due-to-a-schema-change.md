---
title: "What happens if a projection on a dataset breaks due to a schema change?"
source_url: "https://community.palantir.com/t/4095"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0467b00f29975fd93c6e6873814f9644a016db4713fb7d96b9c5da208816197a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What happens if a projection on a dataset breaks due to a schema change?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-04T13:56:35.232Z updated=2025-06-04T13:56:35.232Z -->

I have a dataset, which I created projections on. Due to a schema change, the projection might fail some day. What will happen ? Will the projection alone fail ? Will the dataset become unreadable ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-05T08:36:09.463Z updated=2025-06-05T08:36:09.463Z -->

When a build of a projection fails or the projection is not up-to-date with the dataset, the downstream builds will use the dataset instead. While it may have a performance impact if that projection was used in those builds, it will not prevent the downstream build from running or make the dataset unreadable.
