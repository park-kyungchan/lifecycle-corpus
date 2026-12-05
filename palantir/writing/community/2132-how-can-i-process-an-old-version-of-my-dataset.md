---
title: "How can I process an old version of my dataset?"
source_url: "https://community.palantir.com/t/2132"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "50ca0c72e6cf34ea252c3bc8eb98287dea5dd00ccc4dba1f541874a4ba090ded"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I process an old version of my dataset?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-09T10:49:04.509Z updated=2024-12-09T10:49:04.509Z -->

In code repositories, I would like to access an “old version” of my input dataset.

The goal would be to recover from a mistake in the data being loaded, and hence being able to “revert back” to an older version of the data that was produced.

In an ideal world, I would like to create a branch, specify a transaction range, and read from it, and save it to an output dataset.

I see there are as well APIs to fetch files in the documentation: https://www.palantir.com/docs/foundry/api/datasets-v2-resources/files/get-file/

How can I process an old version of my dataset ? Create a new output that matches this old version of my input (potentially an identity transform) ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-09T12:39:20.555Z updated=2024-12-09T12:39:20.555Z -->

In Code Repositories, there is no way to select a specific input transaction (see the existing [Input Class parameters](https://www.palantir.com/docs/foundry/transforms-python/transforms-python-api-classes/#input)). However, you can call the [createBranch](https://www.palantir.com/docs/foundry/api/datasets-resources/branches/create-branch/) endpoint which takes a `transactionRid` parameter that can be set to a previous transaction. Then you would be able to use this branch in your transform (`branch` being a parameter of the Input class).
