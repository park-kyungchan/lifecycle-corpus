---
title: "Build run time for pipeline builder has increased from 2 minutes to 2 hours with minimal changes"
source_url: "https://community.palantir.com/t/1696"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e05d633f2d1b1d1a06978abb79832968a5ba80ec9ccedd2426ba98df48d22c16"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (9 of 9 regular posts); usernames omitted."
---
# Build run time for pipeline builder has increased from 2 minutes to 2 hours with minimal changes

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T19:44:11.236Z updated=2024-10-30T19:44:11.236Z -->

Hi,

We are trying to run a build on pipeline builder but it is taking an unexpected longer amount of time (from 2 minutes to 2 hours). It looks like it is running.

I see that the pipeline has changed recently since last successful run but the change is not too drastic adding another dataset that’s around 16MB only. This data set is being unioned and some simple filtering is happening only.

Any ideas on why the build time would change so much with such few changes?

[![Screenshot 2024-10-30 at 7.42.24 PM](https://canada1.discourse-cdn.com/palantir/original/2X/a/a0f2caca7fcec6edfeba769b895250ff53141247.png)Screenshot 2024-10-30 at 7.42.24 PM468×202 11.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a0f2caca7fcec6edfeba769b895250ff53141247.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T19:47:39.013Z updated=2024-10-30T19:47:39.013Z -->

Hey @user, is this a snapshot or incremental pipeline (any chance it accidentally snapshotted when it was incremental previously?)

And just to confirm there are no joins or aggregates or anything that should be changing the row count other than the union? What build profile are you on?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-31T08:36:13.207Z updated=2024-10-31T09:08:01.709Z -->

- 

Snapshot

- 

Medium Build Profile

- 

There are no joins or aggregates. The biggest thing is the union. The new dataset that is being added to the union is 16.6MB. It is being unioned to 2 other datasets that are approximately 2-3MB.

- 

The transforms include:  normalize column names, renaming a column, 2 case statements, 2 extract date parts, casting to a double, apply to multiple columns which casts columns to a string, regex replaces, and a filter.

- 

After 15 hours it failed with the following message:

Module (i.e. driver) ran out of memory

Message not helpful?

The driver running the job ran out of memory while running your job. Common reasons include

-Broadcasting large datasets. If query plan for this job contains broadcast joins, consider removing them from your code (if manually applied) and disabling automatic broadcast join by applying the AUTO_BROADCAST_JOIN_DISABLED profile; or increasing driver memory.

-Using .collect() or other Spark actions that retrieve data to the driver.

-Doing computations locally on the driver, using for example Pandas

-Having a large number of tasks

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-31T09:13:57.391Z updated=2024-10-31T09:13:57.391Z -->

I just tried two things to try and debug:

1. Remove the new dataset from the union but it is still building

2. Small build profile but it was still running after 10 minutes

From these tests, it doesn’t seem like  it is something wrong with the dataset or the build profile

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-10-31T10:30:20.858Z updated=2024-10-31T10:30:20.858Z -->

Ok after going through the pipeline transform by transform node, I found that the filtering step seems to be the culprit. Not sure why this is so intensive.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-10-31T11:55:01.653Z updated=2024-10-31T11:55:01.653Z -->

Are the build profiles natively accelerated? Or are you using the default small and medium ones

[![Screenshot 2024-10-31 at 7.54.44 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e80e52fb49053d5d7853b5aecf65afcaf0acd84e_2_381x500.png)Screenshot 2024-10-31 at 7.54.44 AM1006×1318 116 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e80e52fb49053d5d7853b5aecf65afcaf0acd84e.png)

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-10-31T13:00:53.700Z updated=2024-10-31T13:00:53.700Z -->

Not using native acceleration

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-11-05T05:43:29.907Z updated=2024-11-05T05:43:29.907Z -->

Could you please share the physical plan of the 2 min and the 2hours runs ?

Please remove any sensitive information

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2024-11-05T18:15:16.337Z updated=2024-11-05T18:18:57.467Z -->

Iterated with @user and it looked like from the stack trace it was doing constraint propagations. Turning off constraint propagations (screenshot below) fixed the build time:

[![Screenshot 2024-11-05 at 1.14.25 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7af8b8732c410ce8d4c85c1562aacec8ecf638cf_2_665x500.jpeg)Screenshot 2024-11-05 at 1.14.25 PM1920×1442 100 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7af8b8732c410ce8d4c85c1562aacec8ecf638cf.jpeg)
