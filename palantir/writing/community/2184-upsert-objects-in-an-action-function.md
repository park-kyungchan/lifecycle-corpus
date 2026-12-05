---
title: "Upsert objects in an Action function"
source_url: "https://community.palantir.com/t/2184"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ef6b8ca82df66b8a215a5456368183ea5cde10c4448dbb24ae1a6796f61a35d6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Upsert objects in an Action function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-11T21:29:50.200Z updated=2024-12-11T21:30:28.594Z -->

Is there a first-class way to upsert objects in an Action? I’d like to do code like

```
const resource = Objects.create().resourceType(possiblyDuplicateId)
resource.updated_at = ...

```

and have it create a new object if necessary, or update data for the existing object with that id. When I try this code in a function currently, it gets an error for duplicate ids.
