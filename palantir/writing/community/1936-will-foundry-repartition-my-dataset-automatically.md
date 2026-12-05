---
title: "Will Foundry repartition my dataset automatically?"
source_url: "https://community.palantir.com/t/1936"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fecfb12721d91c5f39149164fd24bd5d38dc109664c5c238c701be0f203cb999"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Will Foundry repartition my dataset automatically?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-19T18:10:56.660Z updated=2024-11-19T18:10:56.660Z -->

I have a dataset full of parquet files without a schema applied. I read them using `ctx.spark_session.read.parquet(list_of_files)` and write them to the output. Will Foundry keep the input partitions or will it run an expensive repartitioning step?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-20T09:02:32.905Z updated=2024-11-20T09:02:33.048Z -->

Hi!

If you just read the Parquet files and write them back without any transformations and without specifying any new partitioning scheme, Spark should preserve the original input partitions and avoid an expensive repartitioning step.

However, if you do any operations in the middle (filter, join, …), Spark might decide to repartition the data based on the transformation logic and the optimization strategies in place. It obviously applies if you do a .repartition or .coalesce as well.

To be very explicit, Spark will be calling the shots there!
