---
title: "Is it possible to use native acceleration with single core compute?"
source_url: "https://community.palantir.com/t/1671"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a6eabdf672c3ee3c5bbe3461fea00dbfab5b6a6331dfc7db7af265c423ae5f3e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Is it possible to use native acceleration with single core compute?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-29T11:49:29.142Z updated=2024-10-29T11:49:29.142Z -->

I want to use native acceleration but the data volume is not massive, so :

```
@configure(profile=[...],
    backend=ComputeBackend.VELOX)

```

I would like to use a single node compute, so, the spark profile:

```
@configure(profile=["KUBERNETES_NO_EXECUTORS", ...])

```

Is it possible to use both at the same time ?

As it seems that the OFFHEAP Fraction is enforced, such below statement would not work ? For instance:

```
@configure(profile=["KUBERNETES_NO_EXECUTORS", ..."EXECUTOR_MEMORY_EXTRA_EXTRA_SMALL", "EXECUTOR_MEMORY_OFFHEAP_FRACTION_HIGH"],
    backend=ComputeBackend.VELOX)

```
