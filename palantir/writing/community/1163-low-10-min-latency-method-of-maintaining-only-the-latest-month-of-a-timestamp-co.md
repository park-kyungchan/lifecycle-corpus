---
title: "Low (<10 min) latency method of maintaining only the latest month of a Timestamp column on an extremely large incremental input dataset using pipeline builder"
source_url: "https://community.palantir.com/t/1163"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fcc64e52cb3d55fb53d08621bf63a34577a555dab1d0318f7a2cd35c343d648b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Low (<10 min) latency method of maintaining only the latest month of a Timestamp column on an extremely large incremental input dataset using pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-27T19:05:01.599Z updated=2024-08-27T19:05:01.599Z -->

We have a very large incremental input that builds every 10 minutes adding ~100K rows).

The implementation as can be down in code repositories is as follows:

Read past_output with output.dataframe(“previous”). Filter out rows with Timestamp < 30 days ago. Append this to the incremental rows from the input. Set output mode to replace. Done.

We want to do this in pipeline builder.

The suggestion I received was to use an intermediate incremental output dataset with a retention policy (to keep size minimal), then adding the incremental input dataset with the intermediate output to get the past month of output.

Let me know if anyone has any other ideas!
