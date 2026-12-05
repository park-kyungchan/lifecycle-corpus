---
title: "How long does the LLM Block Cache Saved Results?"
source_url: "https://community.palantir.com/t/3852"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "64a3c8258ddf19788563355973f4b56677655f2785f8716488aaacaa2002265e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How long does the LLM Block Cache Saved Results?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-13T13:06:26.705Z updated=2025-05-13T13:06:26.705Z -->

If I run the LLM Block in Pipeline Builder and choose to ‘Skip Recomputing Rows’ how long will those results be stored, if there is any cap?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-13T13:25:11.345Z updated=2025-05-13T13:25:11.345Z -->

There isn’t a time cap! They will be stored until you clear the cache or there’s a breaking change that clears the cache (eg. changing the output schema)
