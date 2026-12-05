---
title: "Pipeline with dynamic number of inputs"
source_url: "https://community.palantir.com/t/175"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "037a1b85d522536cfe4c71617104c3ad762cfcffa16e235c39af7b1fcd1e7048"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Pipeline with dynamic number of inputs

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-30T16:19:42.375Z updated=2024-04-30T16:19:42.375Z -->

Can I have a pipeline with a dynamic list of inputs? For example, taking all datasets from a folder as an input

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-30T16:22:02.194Z updated=2024-04-30T16:22:02.194Z -->

Unfortunately this isn’t possible with Pipeline Builder at the moment. When you want to add a new input, you will need to add it to the pipeline manually.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-02T08:55:03.424Z updated=2024-05-02T08:55:03.424Z -->

This workflow could potentially be achieved in Code Repositories, using the *[Compass File Lister](https://www.palantir.com/docs/foundry/building-pipelines/compass-file-lister/)* Logic Flow (Beta):

> Compass file lister is an automation that lists rids (resource identifiers) of resources in a given **input folder** into a Code repository.
