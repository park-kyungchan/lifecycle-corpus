---
title: "Module (ie driver) ran out of memory for magritte task"
source_url: "https://community.palantir.com/t/3001"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3ba00c454022ce6f14d9b131b5c802e8b8e50af74a247b24584ec082c32699f0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Module (ie driver) ran out of memory for magritte task

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-26T11:31:12.240Z updated=2025-02-26T11:31:12.240Z -->

We have a direct connection set up and started to use `magritte-paging-inc-param-call` and since then we started getting a driver out of memory error

`Module (i.e. driver) ran out of memory Message not helpful? The driver running the job ran out of memory while running your job. Common reasons include -Broadcasting large datasets. If query plan for this job contains broadcast joins, consider removing them from your code (if manually applied) and disabling automatic broadcast join by applying the AUTO_BROADCAST_JOIN_DISABLED profile; or increasing driver memory. -Using .collect() or other Spark actions that retrieve data to the driver. -Doing computations locally on the driver, using for example Pandas -Having a large number of tasks If the problem persists, try increasing the driver memory by modifying your Spark profile.`

So I have two questions:

- what does setting the `transactionType` to `Snapshot` and `incremental` to `true` at the same time do? Does it run in incremental mode or not? from the transaction history, it looks like it still runs in snapshot mode?

- what are some ways to fix that memory issue? I am guessing the default profile here is SMALL? depending on the environment, the file size can be large, in the last successful build there were 548 files for 2.6GB but it can be more

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-27T11:01:07.028Z updated=2025-02-27T11:01:07.028Z -->

The only that I’ve found to increase the spark profile is via the API, however this is not picked up when deployed by templates
