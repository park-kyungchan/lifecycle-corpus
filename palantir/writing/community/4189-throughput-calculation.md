---
title: "\"Throughput\" Calculation"
source_url: "https://community.palantir.com/t/4189"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ba1b5f442f57f5eb5490394e5a86b0c3bfaec419e115854e7190dc8309c58692"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# "Throughput" Calculation

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-11T19:42:43.805Z updated=2025-06-11T19:42:43.805Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e24fec3cf9fc3f975920495d2b5ae4668831a28d_2_626x500.jpeg)image720×575 84.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e24fec3cf9fc3f975920495d2b5ae4668831a28d.jpeg)

Does anyone know the best way to perform this kind of aggregation/windowing “throughput” metric? Pipeline would be best, contour and TwoDimensionalAggregation functions are less ideal but could work.Basically, we have data structured in the form of (`patient_id` `entry_time` `exit_time` ). We’re looking to bucket across weeks/months/days (any arbitrary time unit) and get the count of patients per bucket where the range `[patient.entry_time, patient.exit_time]` overlaps with `[bucket.start_time, bucket.end_time]` . For now, we’re okay with doing this once (so it doesn’t need to be super performance optimized), but we’re keeping in mind the possibility that this will need to populate a dashboard that gets updated daily.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-11T20:59:43.931Z updated=2025-06-11T21:00:14.738Z -->

Hey @user, so assuming you have your patient dataset that looks like patient_id, entry_time, exit_time, and a dataset that has your day/week/month time buckets, I would just cross join and filter for overlaps in Pipeline builder.

Pyspark logic if it helps:

```
df_cross = df.crossJoin(buckets)
df_overlap = df_cross.filter(
    (df_cross.entry_time < df_cross.bucket_end) &
    (df_cross.exit_time >= df_cross.bucket_start)
)
df_overlap.select(
    "patient_id", "entry_time", "exit_time", "bucket_start", "bucket_end"
)

```

After that, you can aggregate and count the patients per bucket.
