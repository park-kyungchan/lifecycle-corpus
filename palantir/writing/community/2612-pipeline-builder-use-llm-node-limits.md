---
title: "Pipeline Builder Use LLM Node Limits"
source_url: "https://community.palantir.com/t/2612"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a487aac44530d0bd19cd8e6d6bf1a7fdd84730f15460047fb2da4e68e399c631"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline Builder Use LLM Node Limits

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-22T16:49:19.290Z updated=2025-01-22T16:49:19.290Z -->

Are there any upper bound constraints on the number of rows that can be cached when using the Skip Recomputing Rows feature of the UseLLM Node?

On a related note, are there any upper limits to how many rows an LLM Node can process (separate from Language Modeling Service Limits)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-22T18:21:47.842Z updated=2025-01-22T18:22:23.582Z -->

There is not a hard upper bound constraint for the Skip Recomputing Rows feature! If you are ever having scale issues feel free to flag to us.

There may be rate limits coming from our Language Model Service but there’s also no hard ceiling here
