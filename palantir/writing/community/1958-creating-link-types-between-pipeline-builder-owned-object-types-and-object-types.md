---
title: "Creating link types between Pipeline Builder owned object types and object types not owned by Pipeline Builder"
source_url: "https://community.palantir.com/t/1958"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e8ae3e33b01134d8ee4e291dae00e96970d85b33b035766b1d062f2728f1c4b7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Creating link types between Pipeline Builder owned object types and object types not owned by Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-21T14:16:06.988Z updated=2024-11-21T14:16:06.988Z -->

Hi,

Is it possible to create link type between an object type owned by Pipeline Builder pipeline and an object type that a user has access to but is not owned by the same Pipeline Builder pipeline (e.g. created in another PB pipeline or through OMA)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-21T14:25:39.183Z updated=2024-11-21T14:25:39.183Z -->

You can create link types between objects owned by Pipeline and objects owned by OMA in the OMA app, but these links won’t visibly show in your Pipeline Builder graph.

Currently, links defined in Pipeline Builder can only use objects created within the same pipeline.

https://www.palantir.com/docs/foundry/pipeline-builder/outputs-add-ontology-output/#add-a-link-type-output
