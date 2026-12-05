---
title: "Allow Upstream Retention in Pipeline Builder"
source_url: "https://community.palantir.com/t/793"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "077ec4798638f739231b117c70db8c6d46c82574fff571588adfa79c8c502a8c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Allow Upstream Retention in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-22T14:24:24.193Z updated=2024-07-22T14:24:24.193Z -->

I am looking to allow for my incremental pipeline builder to continue working incrementally even when my upstream dataset has data retentioned out. In python this can be done with allow_retention=True. Is there an equivalent of this for Pipeline Builder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-25T11:57:24.474Z updated=2024-07-25T11:58:17.555Z -->

This is the default incremental option for Pipeline Builder, which you can think of as the equivalent to the [IGNORE_INCREMENTAL_DELETES option in Java Transforms](https://www.palantir.com/docs/foundry/transforms-java/incremental-transforms/#advanced-features).
