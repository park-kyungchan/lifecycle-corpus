---
title: "Object Set Filter in Logic"
source_url: "https://community.palantir.com/t/3634"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d5695d36074c490da57f4f8a8b8621f7997bae1665aa775135a13fe7bdfa7fb7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Object Set Filter in Logic

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-23T09:30:39.799Z updated=2025-04-23T09:30:39.799Z -->

For a logic function, say I have two inputs:

1. Array with some IDs

2. An object set

For this object set, I want to get all objects that have a property p = any of the IDs in my array. How would I do this?

For the example below, instead of ‘equals’, I’d want to have something like “includes any of”. Is there a way to do this without a FoO?

[![Screenshot 2025-04-23 at 10.25.04 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a30c08dbf9345ce1c8277c3a6a778a4f118df280_2_690x355.png)Screenshot 2025-04-23 at 10.25.04 AM997×513 18.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a30c08dbf9345ce1c8277c3a6a778a4f118df280.png)
