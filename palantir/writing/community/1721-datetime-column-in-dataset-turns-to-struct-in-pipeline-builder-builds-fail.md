---
title: "DateTime column in dataset turns to struct in Pipeline Builder, builds fail"
source_url: "https://community.palantir.com/t/1721"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "06143556ac43c14695ea4edfff1ab7b5734e0821945af7b01f89ac9034eb20cf"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# DateTime column in dataset turns to struct in Pipeline Builder, builds fail

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-31T17:28:59.948Z updated=2024-10-31T17:28:59.948Z -->

Multiple points of weirdness.

- I’ve uploaded a raw dataset from a CSV. When I view the dataset, I see a `lastRefresh` column with `DateTime` type. Values are rendered like `2024-08-27T18:22:14.800Z`. However, when I build a pipeline off this raw dataset, as soon as I apply the first transform `lastRefresh` appears as a Struct in the preview with fields “timestamp” and “offset”. This happens even though the transform doesn’t touch the `lastRefresh` column.

- When I ignore the type change and extract the datetime value using “Get Struct Field” transform, my deployment fails with error `org.apache.spark.sql.AnalysisException: [INVALID_EXTRACT_BASE_FIELD_TYPE] Can't extract a value from "lastRefresh". Need a complex type [STRUCT, ARRAY, MAP] but got "STRUCT<timestamp: TIMESTAMP, offset: INT>"`. This error seems self contradictory.

Any idea what’s going on?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-04T16:25:07.462Z updated=2024-11-04T16:25:07.462Z -->

> 2024-08-27T18:22:14.800Z

Hello! What are the values looking like prior to upload to foundry?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-04T16:41:56.413Z updated=2024-11-04T16:41:56.413Z -->

The CSV values are exactly as they appear in Foundry, for example `2024-08-27T18:22:14.800Z`

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-04T16:52:45.995Z updated=2024-11-04T16:52:45.995Z -->

Can you try “extract many struct fields”?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-11-04T23:45:34.431Z updated=2024-11-04T23:45:34.431Z -->

For future reference, we got a work around by immediately casting the datetime to string and then doing whatever you want with the string inside PB. We’ll track the bug in a GH issue for a long term fix ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)
