---
title: "Different spark profiles for incremental vs snapshot?"
source_url: "https://community.palantir.com/t/3875"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4c7517ecf8ea78d38095d6ae65d6017c4f013ceb97d4c5481b246146d6b10e8d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Different spark profiles for incremental vs snapshot?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-15T11:58:00.931Z updated=2025-05-15T11:58:00.931Z -->

Questions related to transforms in a spark pipeline, likely in Code Repository:

**Is it possible to have different profiles for incremental builds vs snapshot builds ?**

As a general usecase, having a dynamic number of executors via dynamic allocation profiles is possible, but for memory allocation there isn’t the same flexibility, hence the above questions.

To my knowledge, Spark does not currently support dynamic adjustment of memory for executors after the application has started, so it should not be possible to tweak the spark allocation after a build started.
