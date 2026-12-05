---
title: "How to use Virtual Tables for a Very Large Dataset"
source_url: "https://community.palantir.com/t/3443"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0cc8021a53e60af607f8d8ec0d9a558cf535a46f6c9f03c511e0270a6df7c4fe"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to use Virtual Tables for a Very Large Dataset

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-08T15:20:11.938Z updated=2025-04-08T15:20:11.938Z -->

I was wondering whether you can load a filtered view for a virtual table or not pull in the full table in transformations? We have a very very large table that breaks preview when trying to load - so I haven’t been able to confirm whether the connection is set up correctly either. I’m trying to use the Split feature in pipeline builder but this also relies on preview working so it isn’t loading either.

In general, it would be great if we can only load a filtered view (similar to incremental in data connection) but use virtual tables because the data changes often including historic data, we only need the last 3 months though.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-08T15:26:45.179Z updated=2025-04-08T15:26:45.179Z -->

Hey Zoe!

This largely depends on what upstream/source system you are using the virtual table on.

If the connection is JDBC based(such as snowflake), a lot of the query can be done in the upstream source system allowing a lot of the data to be filtered away. (Assuming your query contains a filter).

For raw parquet files however, depending on the partitioning, filtering can/can-not be possible, which can cause preview to fail on large datasets.

You could also get a better idea of what’s going on if you could get the spark query plan by running it as an actual build.

If you could share the upstream type I could give more specifics about how we handle that case.
