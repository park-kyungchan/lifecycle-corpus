---
title: "What type of window is used for \"Outer caching join\" in pipeline builder?"
source_url: "https://community.palantir.com/t/176"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "db0171497aace6aaf1d2bec9723fde290b6627ebee02c1b4543bcd513d648c2d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What type of window is used for "Outer caching join" in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-30T19:10:11.215Z updated=2024-04-30T19:10:11.215Z -->

In the “Outer caching join” board in streaming pipelines in Pipeline builder, what type of cache is used? Is the cache timer reset every time a new row with the same ID appears or is it based on the first ID?

Example:

I have a join between two streams A and B with joining based on `id` and cache set to 4 hours.

Then these events come in stream A:

- T+0:00 id: 1, val: a

- T+0:30 id: 1, val: b

- T+1:30 id: 1, val: c

Does the record for val: c expire at T+4:00 or T+5:30?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-01T20:37:46.307Z updated=2024-05-01T20:37:46.307Z -->

> row

- T+0:00 id: 1, val: a

- T+0:30 id: 1, val: b

- T+1:30 id: 1, val: c

> Does the record for val: c expire at T+4:00 or T+5:30?

Hey there, in this situation after all three records are processed, the 3rd record with val: c will be stored in the cache and will be expired at T+5:30. We update the timer every time a new record with the given key is processed
