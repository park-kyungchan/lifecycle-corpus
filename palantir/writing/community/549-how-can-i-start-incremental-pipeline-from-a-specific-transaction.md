---
title: "How can I start incremental pipeline from a specific transaction"
source_url: "https://community.palantir.com/t/549"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2a91b96e3b0d5c9e45280891d951c7d5153d0e0dd0077fd8bffc54b25159f192"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I start incremental pipeline from a specific transaction

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-27T17:14:44.770Z updated=2024-06-27T17:14:44.770Z -->

Hello, I have a very large historical dataset. I want to apply some transformations and create a new dataset that’s derived from the first dataset. However, since the dataset is really large, I want to only consider the data from a specific date and make it incremental. I know how to make it incremental starting from today but I want to make it incremental starting from June 1st.

Is there a way to make an incremental build starting from a specific transaction of the input dataset? Alternatively, is there another way I can achieve what I want?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-27T18:22:08.026Z updated=2024-06-27T18:22:08.026Z -->

If you have a column in your dataset that has the timestamp can you filter your output to only keep the data from June 1st onwards and then make all future transactions starting from today incremental?

What would be the benefit of making a dataset incremental starting from a past date since you already computed those rows in your snapshot transaction?
