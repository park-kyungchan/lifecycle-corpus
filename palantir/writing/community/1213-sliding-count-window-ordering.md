---
title: "Sliding Count Window Ordering"
source_url: "https://community.palantir.com/t/1213"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "845ff8bc76c4bb056761ac6bc8dbf4108e0a0065f38e5f6ac6bf4fd7470427f5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Sliding Count Window Ordering

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-03T21:17:29.084Z updated=2024-09-03T23:56:53.190Z -->

I’m utilizing a Flink `sliding count window` (with count 2) with a `collect distinct array` aggregate to detect when a value changes. If the stream comes in in order, can I guarantee the values will be added to my array in the same order? Also, I’m partitioning by `key`

So if I’m looking at `my_property` with a window count of 2 and slide 1 for `key_1`, and `my_property == foo` at t0 but `my_property == bar` at t1, can i guarantee my array will be ordered like `[foo, bar]` …I realize this assumes my stream is coming in in order, but let’s just say it does.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-05T17:33:07.759Z updated=2024-09-05T17:33:07.759Z -->

Yes the order is guaranteed to be respected based on whatever partition key you are using, given that the input is keyed correctly.
