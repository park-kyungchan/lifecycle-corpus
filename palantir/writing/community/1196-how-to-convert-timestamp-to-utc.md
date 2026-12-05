---
title: "How to convert timestamp to UTC?"
source_url: "https://community.palantir.com/t/1196"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9f073e63e0f0137d12f537317995ef13b865a6226e8f4ab1d5ee10622a6a7f70"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# How to convert timestamp to UTC?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-02T08:55:57.345Z updated=2024-09-02T08:55:57.345Z -->

I’m ingesting data from some SQL-like system, where I do a `SELECT * from TABLE`.

One of the column is of `Timestamp` type and I would like to make sure we store the timestamp in UTC.

How can I convert this timestamp to UTC ? Which syntax will work ? Is there anything to be aware of ?
