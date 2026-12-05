---
title: "Timeseries Sync not building from \"Update\" input dataset"
source_url: "https://community.palantir.com/t/441"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5257c32ead34ea1867f74b26e18eec996bb1422f6def3f68faff4ce669717fe8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Timeseries Sync not building from "Update" input dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T08:39:46.736Z updated=2024-06-17T08:39:46.736Z -->

We have a timeseries sync that is not triggering build from an input that has Update transactions. This results in in the timeseries being stale. When I force build then the timeseries runs the build and gets the up-to-date data. How can we avoid needing to do force-builds?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-17T17:32:53.424Z updated=2024-06-17T17:32:53.424Z -->

Hey could you check the build schedule for the sync run? I’m curious if the schedule is on input update or on some polling period.
