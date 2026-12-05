---
title: "How does LLM caching work in Pipeline Builder?"
source_url: "https://community.palantir.com/t/1773"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "37d4e5e22a2b3c1adbf201bf4042b4e1bfb64b5de6b3884baf6dc0fd7dba3799"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How does LLM caching work in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-06T15:49:07.212Z updated=2024-11-06T15:49:07.212Z -->

hey, three questions on LLM caching inside pipeline builder

1. does `skip recomputing rows` for useLLM nodes only work when the temperature is set to 0

2. how long does the cache live and is there a size limit? `x rows` times `y useLLM blocks`

3. how does this work together with the caching on the platform level for general LLM usage on AIP?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-06T15:52:36.543Z updated=2024-11-06T15:53:29.749Z -->

1. skip recomputing rows will work on any temperature

2. There is no set time or size limit. If you get to any state where you are experiencing degraded performance or issues with time and size let us know!

3. LMS has their own caching mechanisms, but it’s not as granular as the skip recomputing rows in Pipeline Builder since we keep track of a mapping based on the keys you provide. The LMS cache also isn’t guaranteed to persist
