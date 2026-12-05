---
title: "When resources are moved to another project - how are are cost attributed?"
source_url: "https://community.palantir.com/t/5444"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3485301529cb952b68a2c736f8c6cdc30b2498d0cd4257b2301a66c08c5248dd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# When resources are moved to another project - how are are cost attributed?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-13T10:14:37.531Z updated=2025-11-13T10:14:37.531Z -->

I have a resource that consume compute-seconds/storage/etc.

I move this resource from Project A to Project B.

Will its cost be attributed to Project A ? Project B ? At the time of when it was in Project A to project A and in Project B to Project B ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-13T10:14:53.636Z updated=2025-11-13T10:14:53.636Z -->

When you move resources between projects, the cost (usage) is only allocated to the new project after the resources are moved.

Historic usage remains assigned to the original project and does not get retroactively re-assigned.
