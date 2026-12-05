---
title: "Repartitioning on an incremental dataset in PB doesn't seem to work"
source_url: "https://community.palantir.com/t/2623"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "09cf4a6a86ce78c1a80702a206958143e76796de90badc4c314ebec889190316"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Repartitioning on an incremental dataset in PB doesn't seem to work

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-23T14:29:20.652Z updated=2025-01-23T14:29:20.652Z -->

Hi! Am I correct in assuming that if we add a repartition board to the transformations performed on an incremental dataset and then replay this incremental dataset on deploy, we should expect the entire dataset (from the start of the data) to be repartitioned?

If so, it is not the behavior I’m experiencing. Essentially I have a dataset of 8.2GB that is backed by 50,000 files, and I followed the process described above and set the number of partitions to be 50. I replayed the dataset, and the repartitioning didn’t happen. What might be the cause of it?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-24T16:40:17.060Z updated=2025-01-24T16:40:17.060Z -->

Hey, the write mode might be an issue here. If you have a snapshot replace write mode, for example, that performs a left join between the old and new data after your coalesce operation, and as a result your data might be repartitioned to a different number of files than you would expect. To ensure that you’re outputting the correct number of files, you’ll want to make sure that the coalesce operation comes at the end of the pipeline and that you’re using the default write mode.
