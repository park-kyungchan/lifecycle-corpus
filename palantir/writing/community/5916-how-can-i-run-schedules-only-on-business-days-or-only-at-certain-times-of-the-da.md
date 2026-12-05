---
title: "How can I run schedules only on business days or only at certain times of the day?"
source_url: "https://community.palantir.com/t/5916"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-01-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3c25c0d2c11197b99f65e78e60aaca95de059844abfc8c6df2e2efa51c1b1473"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I run schedules only on business days or only at certain times of the day?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-01-26T20:43:48.647Z updated=2026-01-27T09:27:54.774Z -->

I have a schedule which only needs to be live during business hours? 9am-5pm ET. What is the best way for me to accomplish this in Foundry?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-01-26T20:45:33.046Z updated=2026-01-26T20:45:33.046Z -->

You can use [cron](https://www.palantir.com/docs/foundry/automate/condition-time#cron-expression) to schedule builds (or [automate](https://www.palantir.com/docs/foundry/automate/condition-time#cron-expression)) to run on business days or select times (ie business hours) only. This can be a huge saver on both transforms as well as funnel. You’ve just got to change the schedule to advanced and enter some quick details.

[![Screenshot 2026-01-23 at 3.25.59 PM (1)](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/df1f1f0dd8543157dd551a0b427621fd9af340c0_2_690x252.png)Screenshot 2026-01-23 at 3.25.59 PM (1)1424×522 34.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/df1f1f0dd8543157dd551a0b427621fd9af340c0.png)
