---
title: "How do I track how much of a stream has been replayed?"
source_url: "https://community.palantir.com/t/1115"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7b8838a5f8425736a4ed4bda39f0da58d05d2f05827897551f3aaf5cf40a6eb5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How do I track how much of a stream has been replayed?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-22T09:55:56.299Z updated=2024-08-22T10:07:50.045Z -->

Hey I am new to streaming, been waiting for almost 30 mins and see no data in my deployment

I selected the replay since beginning of input data option when deploying

I cant tell if I wrote a bad transform that just filtered everything out or if I should just wait because i cannot find any indicator of the replay progress. So how do i check how much of the input has completed replaying?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-23T20:10:26.476Z updated=2024-08-23T20:10:26.476Z -->

Hey @user,

You can track metrics for your stream (total lag, records in, records out, etc.) under the “Monitors” tab of your output stream. To add/remove charts from the view, use the select dropdown which says “X charts selected” at the top left.

[![stream-monitors](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8fd885bf8398bd07c873072fd9b20b093d403537_2_690x349.png)stream-monitors1912×968 59.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8fd885bf8398bd07c873072fd9b20b093d403537.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-29T01:34:04.759Z updated=2024-09-29T01:34:04.759Z -->

hey @user how would i use these metrics to show replay progress?
