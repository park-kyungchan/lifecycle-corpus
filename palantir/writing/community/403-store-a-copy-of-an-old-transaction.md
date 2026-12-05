---
title: "Store a copy of an old transaction"
source_url: "https://community.palantir.com/t/403"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1bd232c4ff8ba9d0e11567b99b031ce46c03eb730ad1587fe6275a49c7ba90e0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Store a copy of an old transaction

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-10T16:44:46.254Z updated=2024-06-10T16:44:46.254Z -->

I have recently changed the semantic version of my incremental dataset, which has caused the outputs to run as a snapshot.

My transform is configured to accumulate files in the output dataset, by reading in the previous output at runtime.

Is there a way that I can safely store a previous transaction in another dataset for reference in the future? I am worried that the previous transaction in my dataset is going to get cleaned up and deleted since it is no longer part of the latest view.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-11T00:00:54.420Z updated=2024-06-11T00:01:32.585Z -->

You should be able to use [https://www.palantir.com/docs/foundry/api/datasets-resources/branches/create-branch/](https://www.palantir.com/docs/foundry/api/datasets-resources/branches/create-branch/) to create a new branch pointing at the transaction in-question. As long as that branch exists, [Retention](https://www.palantir.com/docs/foundry/retention/overview/) should keep that transaction (and all parent transactions in its view).

There *may* be certain combinations of custom Retention policies that would result in the transaction being deleted at some point even with the abovementioned branch-creation, so out of an abundance of caution, I suggest that you double-check your Retention configuration.
