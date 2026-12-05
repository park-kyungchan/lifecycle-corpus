---
title: "Is the \"Aggregate Runtime\" the same as the Compute-Hours cost?"
source_url: "https://community.palantir.com/t/1481"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c038a5535af92c5f4ca94fff736e9756e74d2ba34b3ba493e80e7342bf2c8065"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 7 regular posts); usernames omitted."
---
# Is the "Aggregate Runtime" the same as the Compute-Hours cost?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-08T14:59:02.977Z updated=2024-10-08T14:59:02.977Z -->

Is the “Aggregate Runtime” - which is visible in the Spark Details of a job - the same as the compute-hours cost of a build in RMA?

Specifically, will the aggregate runtime take into account if I exceed the memory-to-core ratio?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-09T14:58:43.392Z updated=2024-10-09T14:58:43.392Z -->

So if I want to get the cost in compute hours, can I just multiply the aggregate runtime with the memory coefficient?

(Trying to understand what a job costs without access to RMA.)
