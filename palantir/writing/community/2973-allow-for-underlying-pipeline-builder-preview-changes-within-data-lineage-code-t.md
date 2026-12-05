---
title: "Allow for Underlying Pipeline Builder Preview & Changes within Data Lineage Code Tab"
source_url: "https://community.palantir.com/t/2973"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0b405a10da46f5f6c56498370451495d39c79ee7f6d61d2826494a032d6f3c11"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Allow for Underlying Pipeline Builder Preview & Changes within Data Lineage Code Tab

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-24T20:21:16.297Z updated=2025-02-24T20:21:16.297Z -->

Was wondering if there was any corresponding functionality to the [*Quick Edit* feature](https://www.palantir.com/docs/foundry/data-lineage/dataset-preview-logic/#logic) for authoring transforms in data lineage? It’d be awesome to be able to update and manage the eddie transforms backing a dataset directly within the monocle UI like we can with authoring transforms.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-24T21:24:25.022Z updated=2025-02-24T21:24:25.022Z -->

Hey @user, thank you for the post.

This ask comes up frequently in two primary forms. The first is yours, in which users would like to edit the underlying Builder logic from within Monocle. The second is a subset of that, in which users would like to see the backing Builder logic in Monocle.

Currently, neither are technically feasible because of the complexities around rendering Builder graphs in Monocle, but there’s active work to enable that. I expect we’ll be able to achieve the second as a result, allowing you to see the corresponding Builder logic when in Monocle. I currently doubt we’ll invest in the first ask of being able to also edit that pipeline though for a few reasons:

- The entire editor is large and complex and won’t fit sanely into a drawer or dialog in Monocle

- Trying to put part of the editor in Monocle may mean pruning off features that are actually required to edit, save, and deploy a pipeline

- The work to enable editing pipelines from different apps is significantly larger and different than the work to enable viewing pipelines from different apps

Viewing Builder logic from Monocle should be available on the order of months. We can strongly tie that readonly view back to the pipeline to make that jumping off point as efficient as possible.
