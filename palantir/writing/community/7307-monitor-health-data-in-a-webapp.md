---
title: "Monitor Health Data in a Webapp"
source_url: "https://community.palantir.com/t/7307"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-10-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "09f069a0397ef9d7212b7f3c7565138aae6f2f58aad5bd9a129c3ecbd78f6ba9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Monitor Health Data in a Webapp

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-10-01T23:05:12.398Z updated=2026-10-01T23:06:44.879Z -->

Hi, what is the best approach for displaying  Foundry Dataset and Pipeline Health checks and monitoring-view alerts in a React web application? Do I need to set up web hooks and only monitor failures or can we use the internal endpoints that pages like the build page hits if we want to continuously monitor?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-10-01T23:09:25.321Z updated=2026-10-01T23:09:25.321Z -->

Hi, are you mainly looking to monitor the status of builds? Or other metrics as well?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2026-10-06T16:03:44.297Z updated=2026-10-06T16:03:44.297Z -->

Just the status of the builds but want to see it in a consolidated place with other webapp related health checks. But after going through the documentation web-hooks seem like the best solution over using the API since I do not need continuous view into the build status.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2026-10-06T16:04:46.999Z updated=2026-10-06T16:04:46.999Z -->

Thank you, I decided to go with webhooks in the end since the goal is to only have items be surfaced if something fails.
