---
title: "Preview on historical dataset"
source_url: "https://community.palantir.com/t/189"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f61f61f0b9cedb09f7c3336a5aef9a08a08daaf53f58f05c877f1ea7c61a52a5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Preview on historical dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-02T12:28:48.815Z updated=2024-05-02T12:28:48.815Z -->

Is there a way to preview or build a transform based on a historical version of the input dataset?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-02T12:56:14.471Z updated=2024-05-02T12:56:14.471Z -->

Specifically in Code Repositories, there is no way to select a specific input transaction (see the existing [Input Class parameters](https://www.palantir.com/docs/foundry/transforms-python/transforms-python-api-classes/#input)). However, you can call the [createBranch](https://www.palantir.com/docs/foundry/api/datasets-resources/branches/create-branch/) endpoint which takes a `transactionRid` parameter that can be set to a previous transaction. Then you would be able to use this branch in your transform (`branch` being a parameter of the Input class).

Additionally, the simplest way to work with historical data is to use Contour: You can very easily change the input dataset version to a previous one, see the [docs](https://www.palantir.com/docs/foundry/contour/change-dataset-version/).
