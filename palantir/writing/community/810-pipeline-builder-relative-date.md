---
title: "Pipeline Builder relative date"
source_url: "https://community.palantir.com/t/810"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "584d2d890d9424362a5da20bb1668c0a02f8f59d6e715fbc7eae049726d71144"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Pipeline Builder relative date

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-23T15:26:07.419Z updated=2024-07-23T15:26:07.419Z -->

What’s the best way to use relative dates in pipeline builder? Have some filters in my pipeline that filter on data before a dynamic date.

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-23T15:39:10.111Z updated=2024-07-23T15:40:27.272Z -->

Hey @user, are you trying to filter on the dynamic date value? You can use current date (under the expression sub tab) and subtract/add from that as needed.

For example, if you wanted to exclude future rows you can filter on the date being on or before the current date.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-23T15:41:01.721Z updated=2024-07-23T15:41:01.721Z -->

Ah perfect, thank you!
