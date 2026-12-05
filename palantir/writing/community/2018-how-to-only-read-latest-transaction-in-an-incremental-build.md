---
title: "How to only read latest transaction in an incremental build?"
source_url: "https://community.palantir.com/t/2018"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "89486bfeff3c106a98e4cf55fb84ee3868b46f38b9331273e3a33acdb1c8c2a5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (10 of 10 regular posts); usernames omitted."
---
# How to only read latest transaction in an incremental build?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-26T14:52:41.143Z updated=2024-11-26T14:52:41.143Z -->

Heyo,

I have a raw dataset that syncs new data on a five minute cadence from a SQL source.

The new files get added as an APPEND transaction. The transaction view for this raw dataset is below:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d8c0b612fdd5143bef003c49ea15f819ba74de73_2_689x239.png)image1194×414 14.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d8c0b612fdd5143bef003c49ea15f819ba74de73.png)

I’d like to have a cleaning build that only reads in the newest transaction’s worth of data, but I’m struggling to figure out how to do this. If I look at the Spark performance of my current job, it spends an awfully long amount of time reading in the files:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/3e123476796694382d5c58e12c92e520475f1374.png)image1242×192 2.77 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3e123476796694382d5c58e12c92e520475f1374.png)

And if I look at the inputs to that build, it’s reading in the entire transaction view as input.

Is there any way to read in just the latest transaction, instead of the entire transaction view?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-26T15:09:38.914Z updated=2024-11-26T15:09:38.914Z -->

Where are you transforming this data? In pipeline builder, transforms?

While there is a bit more of a complicated setup, using code repositories / transforms will give you more control. The best way to grab new rows would be to use the “added” mode in the input ([docs](https://www.palantir.com/docs/foundry/transforms-python/incremental-reference/#incrementaltransforminput)).

Pipeline builder is a bit easier to set up but does not allow you to read the previous output. ([docs](https://www.palantir.com/docs/foundry/pipeline-builder/datasets-computation-modes-for-batch/#incremental-computation)). Make sure you have “incremental” selected on the input:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/d/d7c2b7f2382d06ea022de808981c4a0e677460f8.png)image327×252 11.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d7c2b7f2382d06ea022de808981c4a0e677460f8.png)

Tradeoffs for builder vs transforms can be found [here](https://www.palantir.com/docs/foundry/building-pipelines/considerations-pb-cr/).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-26T15:10:49.838Z updated=2024-11-26T15:10:49.838Z -->

This is already in transforms, with a read mode of “added” ![:frowning:](https://emoji.discourse-cdn.com/apple/frowning.png?v=12)

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-11-26T15:14:24.352Z updated=2024-11-26T15:14:24.352Z -->

One debugging step would be if you’re already in transform to log the files present in your transaction to ensure you’re only reading from the latest files.

Do you have a lot of files per transaction? In the ingest settings, compacting the input files as only one file per transaction might help (if you don’t care about the names of the files).

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-11-26T15:15:43.072Z updated=2024-11-26T15:15:43.072Z -->

Is there multiple transactions on the input dataset since your last build? Added will include everything since the last transaction on the output, not the most recent transaction on input.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-11-26T15:21:24.048Z updated=2024-11-26T15:21:24.048Z -->

- I can look into logging, ty for the tip

- Nope, typically only 2 files per txn (a data ingestion log and the parquet file with the data)

- Hmm, there may be multiple transactions, but the downstream roughly builds right after the upstream finishes (we build the entire clean schedule right after the raw schedule, so sometimes the raw runs a few times before the whole clean finishes). At most there’d be four transactions, which still doesn’t equate to ~30k that it’s taking in right now

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2024-11-26T15:35:08.989Z updated=2024-11-26T15:35:08.989Z -->

Could you also double check from the spark details that you’re running the transaction as incremental?

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-11-26T15:56:54.601Z updated=2024-11-26T15:56:54.601Z -->

Yep it’s running incrementally

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2024-12-02T07:53:13.516Z updated=2024-12-02T07:53:13.516Z -->

> And if I look at the inputs to that build, it’s reading in the entire transaction view as input.

Are you by any chance referring to the following UI element in the history tab for the transaction/build?

![(master) start txn) - (end txn](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0689bb71959cc304ad8e0178938784b808a9bd8e_2_345x39.png)

If so, you may be misinterpreting what this means - this is simply telling you the latest dataset view that the build used, *not* the data that was actually “read in.”

> If I look at the Spark performance of my current job, it spends an awfully long amount of time reading in the files:

A lot of things go on in the gap between the start of the timeline and the first Spark task execution stages (query plan generation, etc.) - you can’t assume that it’s just reading in the files in that time (and in fact, the actual reading of files should happen in the subsequent Spark tasks, unless you’re doing something custom with the filesystem API).

---

<!-- post 10 group=Palantirians admin=False moderator=False created=2024-12-03T17:05:29.121Z updated=2024-12-03T17:05:29.121Z -->

This helps - ty!

After some digging, I think it’s taking a long time to query plan
