---
title: "How to edit a function after unlocking a marketplace deployement?"
source_url: "https://community.palantir.com/t/3969"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0ecef8fa2c98d58fc44450458283b095031287f32366725d07a3535288ea86eb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to edit a function after unlocking a marketplace deployement?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-22T14:11:08.429Z updated=2025-05-22T14:11:08.429Z -->

I have a product which includes functions, running on some objects (in the product or not in the product, shouldn’t matter for this question).

I installed this product on a target environment (e.g. production mode) and now I want - for some hotfix - to unlock the installation to perform some changes.

Given the code repository still references old objects API in the code, is it possible to edit the function in this target environment easily ? without changing all the API references to the new Objects ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-23T19:23:13.002Z updated=2025-05-23T19:23:13.002Z -->

Hi @user , currently we don’t support automatically replacing identifiers in the original source code with API names from the target Ontology when you install the repository.

We do, however, take care of importing all resources from the target Ontology into the installed repository, so the new bindings should be available in the workspace when you open the repo. The best course of action we can recommend right now is to follow the errors flagged in the “Problems” tab to update references that cause compilation errors.
