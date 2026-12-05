---
title: "Adding new columns to incremental dataset schema"
source_url: "https://community.palantir.com/t/1857"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a42afcfe795592d83c599d13455729c3a212070e042b22c6b3e1c68f907f70c1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Adding new columns to incremental dataset schema

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-12T21:54:25.605Z updated=2024-11-12T21:54:25.605Z -->

Hello,

Is it possible to add new columns to a dataset that is being generated incrementally, without changing the semantic version and re-writing the existing dataset history? I would like to add new columns that are included in an incremental dataset moving forward, but it is OK if they are not present in previous, existing transactions.

Could this be accomplished by manually editing the schema of the dataset, or would that cause other issues?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-12T22:04:57.240Z updated=2024-11-12T22:05:39.697Z -->

From a python transform you can append a transaction with extra columns without breaking incrementality. If you try to then remove the columns you will need to resnapshot.

I’m not sure how pipeline builder handles it.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-12T22:29:06.613Z updated=2024-11-12T22:29:06.613Z -->

Is there anything I should be checking here? I am getting the following error when trying to build: `The provided schema doesn't match the actual schema of a previous transaction.`

In that error message, it gives me both the provided and previous schema. I made sure that the existing columns match, not just their names but also data types and nullability. That seems to indicate that the error is because of the new columns I am adding.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-12T22:49:12.773Z updated=2024-11-12T22:49:12.773Z -->

Looks like I got the transform to run. The solution in my case was to manually edit the schema of the incremental dataset to add the new columns I wanted. Worth noting - they are nullable columns, which is how this all works. I will keep an eye on the downstream pipeline that consumes this dataset to make sure it’s still happy.
