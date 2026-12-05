---
title: "How many workshops can I have interacting/editing the same Ontology objects"
source_url: "https://community.palantir.com/t/126"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "87102336a072ec4b81e43d66f38f23a46cb89474807afe280252b740c84234b7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How many workshops can I have interacting/editing the same Ontology objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-18T19:12:39.168Z updated=2024-04-24T09:16:30.853Z -->

In a push to centralize our Ontology and iterate on scalability and reusability we’re looking to consolidate similar Ontology objects. Are there any scalability/load-balancing issues we should be mindful of when doing this? For instance could 10+ applications all use an Ontology object in it and be making edits to the objects in parallel? Are there user scalability limits we should be mindful of?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-01T20:53:47.467Z updated=2024-05-01T20:53:47.467Z -->

No, that should be totally fine from a correctness perspective, but you may need to include more error handling to let users know if their actions are going to conflict with one another.
