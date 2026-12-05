---
title: "Understanding how \"snapshot only new rows\" works"
source_url: "https://community.palantir.com/t/2528"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0de8aa09f0a2148a3a79a0d860eb02dc322c27c66efff63683c751265101aec7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Understanding how "snapshot only new rows" works

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-13T20:02:24.860Z updated=2025-01-13T20:02:24.860Z -->

Hi! I have an incremental PB question – if i configure an output to the write mode: “snapshot only new rows” and hit build twice (without the input data changing), shouldn’t I expect an empty dataset on the second run? asking because I see the same dataset between runs 1 and 2, so I’m probably not understanding something.

my input data is updated via snapshot txns if it matters, and i set the anti-join PK to be all columns.

ty!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-13T20:09:14.777Z updated=2025-01-13T20:09:14.777Z -->

> my input data is updated via snapshot txns if it matters, and i set the anti-join PK to be all columns.

Couple questions: first, is there any non determinism in the pipeline (eg. create uuid, llm calls)? Second, if you go to the output dataset and look at the latest transaction, does it show as completing successfully?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-13T21:11:34.305Z updated=2025-01-13T21:11:48.523Z -->

1. no non-determinism!

2. latest txn does look to have completed successfully

I just tried with notional data (2 rows of unchanging, snapshotted data) and it works as expected: I see 0 rows for the second build.

However, with this much larger dataset (174m rows, 133cols), I do not get 0 rows and instead see all the rows after the second build
