---
title: "Data Connection Agent maxing-out the memory available - is that expected?"
source_url: "https://community.palantir.com/t/311"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1416a741244eb109c88650098147553feb977c97e001f78e98d00b02941c9cce"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Data Connection Agent maxing-out the memory available - is that expected?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-03T11:28:45.995Z updated=2024-06-03T11:28:45.995Z -->

I’m having a Data Connection Agent for which I’m monitoring its metrics in the Data Connection application.

I can see it’s memory usage, CPU usage, etc.

The host has 16GB available, and I see in the metrics that the agent is already using 15+ Gb of memory even if no syncs are running (but syncs ran previously since the agent is online).

Is that expected ?

Sometimes the memory usage drops quickly (2-3Gb are freeing up) and then slowly goes back up. Is that some garbage collection going on that would explain this behavior ? Should I be worried about this memory usage pattern ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-03T12:12:01.345Z updated=2024-06-03T12:12:01.345Z -->

This is not expected, can you please file a support ticket?
