---
title: "Do streaming pipelines support sliding windows based on time instead of event count?"
source_url: "https://community.palantir.com/t/197"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ab08b738a3d1fc7ea5db26dbd3d478144a0278285a7594791a89db20164ef508"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Do streaming pipelines support sliding windows based on time instead of event count?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-03T16:43:27.337Z updated=2024-05-03T16:43:27.337Z -->

Currently, sliding windows in a streaming pipeline assign elements to fixed windows based on a static count. How can they configured to assign elements to overlapping windows based on a period of time, for example, 10 minutes?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-03T19:12:14.807Z updated=2024-05-03T19:12:14.807Z -->

Currently there is no built-in window type that orchestrates a sliding event time window, where rows expire one at a time as the watermark (operator’s sense of the current event time) passes the row’s event time plus the 10 minute expiry.

You may be able to achieve the desired behavior using a session window. By setting a session gap equal to your desired retention length 10 minutes, you are guaranteed each session window contains at least all the rows for each key that occurred within the last 10 minutes of event time, and possibly some rows older than your desired retention. Then you can filter / modify the aggregated output to only contain the parts that occurred within the last 10 minutes of event time.

This solution involves storing more state than you require, which can have performance implications. It is important to keep state size in mind, especially if you anticipate rows with the same key will rarely have a gap larger than 10 minutes, in which case session windows will rarely close and will continue building larger and larger state.
