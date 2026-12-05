---
title: "How can I check if any link exist between 2 objects?"
source_url: "https://community.palantir.com/t/1673"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ab9791b4df710bbdb7456fe41997c6b3ec26de2a12449870b47a8e4176c54955"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I check if any link exist between 2 objects?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-29T11:55:25.257Z updated=2024-10-29T11:55:25.257Z -->

In a Function On Object (FoO) I would like to check if any link exist, but without pulling the objects in memory.

Pseudo code I want to avoid:

```
const linkedObjects = someObject.linkType.all();
if (linkedObjects.length === 0) { ... }

```

Is it possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-29T11:55:58.143Z updated=2024-10-29T11:55:58.143Z -->

You can use the “.isPresent()” syntax

From : https://www.palantir.com/docs/foundry/functions/api-object-sets/
