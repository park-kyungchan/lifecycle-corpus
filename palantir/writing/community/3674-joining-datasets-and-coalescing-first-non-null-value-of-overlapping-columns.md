---
title: "Joining datasets and coalescing (first non-null value) of overlapping columns"
source_url: "https://community.palantir.com/t/3674"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "68555a82f49ace25427165c3d75c0eeb8c65bf7ef5bffad0a8e9d06b45051017"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Joining datasets and coalescing (first non-null value) of overlapping columns

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-25T09:49:55.962Z updated=2025-04-25T09:49:55.962Z -->

Hey! I have two datasets with ~40 overlapping columns that I want to join. If value exists in the overlapping column in dataset A i want to keep it, else use the one from dataset B. I can join them using a normal left join, add prefix and then set up a coalesce for each column but have to do this manually as I’m not able to do a pairwise “apply to multiple columns”. Is there an easier way?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-01T17:04:52.856Z updated=2025-05-01T17:04:52.856Z -->

Hey I think your current approach is the best way to do this today
