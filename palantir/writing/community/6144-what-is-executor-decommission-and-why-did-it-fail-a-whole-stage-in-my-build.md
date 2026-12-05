---
title: "What is \"Executor decommission\" and why did it fail a whole stage in my build?"
source_url: "https://community.palantir.com/t/6144"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-03-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "87770d5e67262c55564c39f4d337ed3674a6b81cf496cfeb176fe8f469c76837"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# What is "Executor decommission" and why did it fail a whole stage in my build?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-03-05T18:34:49.692Z updated=2026-03-05T18:34:49.692Z -->

My Spark job had a whole stage fail:

> **Shuffle stage failing due to executor loss**

> A shuffle stage failed despite retries, indicating repeated loss of executors holding the shuffle blocks. Likely reasons for executor loss may be executors running out of memory or running out of ephemeral storage during shuffle stages. If the failure is caused by executor OOM, audit the use of the join keyword, decrease partition sizes, make sure your data is not skewed, or increase executor memory (possibly just memoryOverhead) to keep the process from crashing. If your job shuffles a lot of data, consider optimizing your shuffle stages (which occur through non-broadcasted joins, groupBy operations, repartitions, etc.), or increase the number of executors to acquire more ephemeral storage capacity.

> For more help debugging, please [read the available documentation](https://www.palantir.com/docs/foundry/optimizing-pipelines/troubleshoot-ooms/).

When I look at the tasks that failed, they all say the executor was decommissioned, for example:

> ExecutorLostFailure (executor 10004 exited unrelated to the running tasks) Reason: Executor decommission: Executor 10004 is decommissioned.

See screenshots:

[![Screenshot 2026-03-05 at 19.33.45](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a5d80ef61f41a842108084632dc7ee8623ceb699_2_690x172.png)Screenshot 2026-03-05 at 19.33.452426×608 88.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a5d80ef61f41a842108084632dc7ee8623ceb699.png)

[![Screenshot 2026-03-05 at 19.33.39](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fc27afa142c02b9eedbbb67a76a53d7c526d8d16_2_690x487.png)Screenshot 2026-03-05 at 19.33.392422×1710 262 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fc27afa142c02b9eedbbb67a76a53d7c526d8d16.png)

What does this mean? How can we prevent it?
