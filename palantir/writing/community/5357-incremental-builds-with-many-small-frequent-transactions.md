---
title: "Incremental Builds With Many Small Frequent Transactions"
source_url: "https://community.palantir.com/t/5357"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "445d6769e8fe62ef49e7868796a1479d9d879c36f7c788d6ed58687825d88809"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Incremental Builds With Many Small Frequent Transactions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-30T15:45:10.664Z updated=2025-10-30T15:45:10.664Z -->

Imagine we have an incremental pipeline that is receiving many update/append transactions in the input dataset, say a data ingest.

Our pipeline does some operation and then appends to the output.

This output dataset is going to have many many files over time with only a few rows / data in each file.

I believe this high number of files with only a small amount of data can negatively effect performance in most other worlfows/apps like downstream transforms or Contour.

Normally in a PySpark or code based transforms you could if you wished incorporate a trigger that executes maybe in the weekends or when the number of files in the output dataset reaches a certain level to basically repartition the entire output dataset into a smaller optimal number of files and snapshot the output.

Is this sort of functionality available in Pipeline Builder? If not, does this become a problem and whats the best way to deal with it?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-30T16:17:32.675Z updated=2025-10-30T16:17:32.675Z -->

Hey I would say using the repartition expression in Pipeline Builder here is your best bet, but we don’t currently have a way to only run a subset of logic on a particular schedule cadence. You would have to go in and snapshot the repartition manually. We will track this as an FR though!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-11-05T13:08:49.351Z updated=2025-11-05T13:08:49.351Z -->

One other idea (if you’re able to enable [Iceberg tables](https://www.palantir.com/docs/foundry/data-integration/iceberg-tables/)) would be to write your Pipeline Builder output as an Iceberg table rather than a dataset, and then run scheduled automatic compaction on the table to rewrite your data files with a more optimal file size. Iceberg allows you to do this without breaking downstream incrementality.
