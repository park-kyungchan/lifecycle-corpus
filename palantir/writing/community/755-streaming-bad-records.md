---
title: "Streaming Bad Records"
source_url: "https://community.palantir.com/t/755"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7fbdc24a3d8b87fe67dc3a1c70339f34a758913639bd44ba25853ea808620804"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Streaming Bad Records

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-17T19:12:54.113Z updated=2024-07-17T19:12:54.113Z -->

We have a pipeline where we create an array of structs of length `N`, where N is found in another column `Column A` in our record. We ran into an issue where we had a bad record (Column A had a value of 300 (instead of usually 0-10). As a result, our pipeline created a new row such that it now exceeded the maximum size for kafka and threw a build error?

Is there any way to purge this record from our stream? What are the best practices for handling “bad records” in streaming?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-18T16:42:35.530Z updated=2024-07-18T16:42:35.530Z -->

You can use `filter rows` transform to remove the row before it reaches the transform that creates the array of structs.

The filter can be defined as “remove rows where the column value is greater than 10”.
