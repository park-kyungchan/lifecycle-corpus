---
title: "Filter files in Foundry dataset based on row dataset"
source_url: "https://community.palantir.com/t/634"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "80196dcfed69dfd139effa1881325b4ac1dc471c75fcca05b7813587380682a3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Filter files in Foundry dataset based on row dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-04T15:27:09.792Z updated=2024-07-04T15:27:09.792Z -->

I have a dataset which is the sync output of an SFTP crawler. I only want to process certain files, and have an auxiliary row level dataset which contains the paths of the files I want to process.

Normally, an inner join on the filepath would do the trick, however calling dataframe.filesystem().files() and then joining will throw a object does not have an attribute `_jdf`  error.

How does one do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-04T15:36:39.122Z updated=2024-07-04T15:36:39.122Z -->

The dataframe on the left side of the join is fine, make sure you are calling .dataframe() on the one you are trying to join with.
