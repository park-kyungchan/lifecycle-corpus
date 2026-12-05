---
title: "Pipeline Builder - Struct column that I need to cast to string for Geometry cleaning"
source_url: "https://community.palantir.com/t/1453"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "34120a748030f7594c994aae017cf9f4c947d38c636a55b1159e78ee1e122c05"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline Builder - Struct column that I need to cast to string for Geometry cleaning

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-04T15:45:32.481Z updated=2024-10-04T15:45:32.481Z -->

In pipeline builder I have a struct column that has `{"coordinates": [], "type": string}` I need to cast this to a string in order to use the GeoJson & prepare geometry transforms. But I’m not seeing anyway to go from Struct → String

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-04T15:59:40.816Z updated=2024-10-04T15:59:40.816Z -->

You can probably use the `Convert data to JSON` expression for this particular use case.
