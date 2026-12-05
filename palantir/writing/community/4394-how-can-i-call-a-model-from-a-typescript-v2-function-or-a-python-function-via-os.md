---
title: "How can I call a model from a Typescript v2 Function or a Python function ? via OSDK?"
source_url: "https://community.palantir.com/t/4394"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e470c697afdc97c25a08556074de4e1df02b7657af41a5cf6ea18d684f63b8db"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I call a model from a Typescript v2 Function or a Python function ? via OSDK?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-04T14:54:50.661Z updated=2025-07-04T14:56:33.213Z -->

In developer console, I would like to expose a model that is hosted in Foundry.

I can’t import a model directly in OSDK nor in a code repo for v2 functions.

How can I expose this model directly ? If possible ?

How can I expose a v2 Function that calls itself this model ? If possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-04T14:55:53.107Z updated=2025-07-04T14:55:53.107Z -->

You can expose a function from a model directly in the Modeling Objective UI.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9e8dc92553277daeee10145e7fb2b17d54408f89_2_690x355.png)image3354×1726 230 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9e8dc92553277daeee10145e7fb2b17d54408f89.png)

See https://www.palantir.com/docs/foundry/manage-models/create-a-model-deployment#3-publish-a-function-for-the-deployment

Given it is a query, it should be importable, for example, in a Python function.

See https://www.palantir.com/docs/foundry/functions/functions-on-models#call-a-model-function-from-python-functions
