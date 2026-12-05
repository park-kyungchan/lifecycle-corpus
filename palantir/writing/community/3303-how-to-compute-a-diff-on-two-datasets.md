---
title: "How to compute a diff on two datasets"
source_url: "https://community.palantir.com/t/3303"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "af25a2b4f19022793d252392905830adfcd03d04ab4f0f4f84cb74a9c13abe37"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to compute a diff on two datasets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-26T19:04:27.261Z updated=2025-03-26T19:04:27.261Z -->

i have two snapshots of the same dataset, the dataset has a primary key and all rows are unique. we want to compute any differences between the datasets, in particular to know which rows were added, updated or deleted. is there a better way to do this than just doing except?

i am also working with Java spark directly.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-26T19:09:23.330Z updated=2025-03-26T19:09:23.330Z -->

I was recommended to use a full outer join on the primary key column. In that case created rows are old.pk == null and new.pk != null, deleted rows are old.pk != null and new.pk == null.

The question is for updated, where old.pk != null and new.pk != null, how do i detect which rows have different data?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-03-26T19:20:39.705Z updated=2025-03-26T19:20:39.705Z -->

As you mentioned, it seems like using ExceptAll would be your best bet. I’m not familiar with Java Spark, but here’s the function in PySpark

[pyspark.sql.DataFrame.exceptAll](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.exceptAll.html)
