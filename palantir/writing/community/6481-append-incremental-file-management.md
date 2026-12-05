---
title: "Append/incremental file management"
source_url: "https://community.palantir.com/t/6481"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "55ec5d7dc083e6d3d3f53195b01b8f850b6b0700bdeac3494df67a981ebe5f80"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Append/incremental file management

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-04-24T14:20:29.316Z updated=2026-04-24T14:20:29.316Z -->

I’m frequently running an incremental transform/append sync and the numbers of files in my dataset is growing too large. How can I manage this?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-04-24T14:22:45.790Z updated=2026-04-24T14:22:45.790Z -->

The two most common ways to manage this are with periodic snapshotting + reapportioning of your data or retention policies.

First, on the repartition strategy, the key thing here will be to have an input which re-snapshots and triggers a repartition. This could be a dummy file (for example a fusion dataset which “rebuilds” every Sunday). That “rebuild” will trigger a snapshot, and you’ll need to add code like the pseudocode below to repartition the files:

```
if not ctx.is_incremental
   get previous version of output
   check file / row count, if it's too large, repartition it and add in new rows processed in this build run

```

> if you added in old rows + new rows and repartitioned, set output mode to “replace”

> otherwise set to “append”

> write outputs

If you don’t care about old files and would be happy with deleting them, you could instead use a retention policy. For retention, you’ll simply need to configure [retention policies ](https://www.palantir.com/docs/foundry/retention/manage-retention-policies)for the datasets you want. This can, for example, wipe out transactions older than 180 days. Be careful while doing this - as defining retention policies for the current view can wipe out your production data and it will be unrecoverable. So only set these up if you’re confident you don’t need the data.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2026-06-01T09:24:13.567Z updated=2026-06-01T10:04:17.111Z -->

We also have a new (currently Beta) feature called pipeline “parameterization” that lets you schedule different logic on your dataset at varying frequency – e.g. a daily append and weekly compaction.

See this example: [https://www.palantir.com/docs/foundry/building-pipelines/parameterization/#example-use-case-periodic-snapshot-jobs-for-an-incremental-transform](https://www.palantir.com/docs/foundry/building-pipelines/parameterization/#example-use-case-periodic-snapshot-jobs-for-an-incremental-transform)
