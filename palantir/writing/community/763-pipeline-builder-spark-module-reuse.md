---
title: "Pipeline Builder Spark Module Reuse"
source_url: "https://community.palantir.com/t/763"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a851b4bf06ded391ed335ef357dc081bf94325505f14f2bee8d203d00d0b6d7b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Pipeline Builder Spark Module Reuse

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-18T17:36:06.514Z updated=2024-07-18T17:36:06.514Z -->

Under what conditions can a pipeline builder generated transform reuse an already live spark module?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-18T18:12:12.859Z updated=2024-07-18T18:12:12.859Z -->

We re-use a live spark module for previewing pipelines but actual pipeline builds request a spark module from Spark Module Manager in the exact same way as code transforms.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-18T18:44:06.749Z updated=2024-07-18T18:44:06.749Z -->

Spark Module Manager will give code transforms (different for SQL transforms) a used spark module, if there is an available module with the same spark profile and the transform comes from the same repository. Is being in the same pipeline builder file equivalent to being in the same repository?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-21T13:39:48.062Z updated=2024-07-21T13:39:48.062Z -->

Transforms Worker uses a number of criteria to determine if a module can be reused which include things like markings, eddie version and a few other things. We’re looking to make some improvements here in the coming weeks which should bump module reuse for Pipeline Builder jobs, I’ll check back in when we have more of an update
