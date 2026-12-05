---
title: "Ontology behavior for many-to-many linked objects"
source_url: "https://community.palantir.com/t/515"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f28b49113bfd6e417c208e1a723524c23480b290ff182aaf405233ad1b9083af"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Ontology behavior for many-to-many linked objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-25T15:16:38.847Z updated=2024-06-25T15:16:38.847Z -->

If I have two object types, `Person`, and `University`, linked in a many-to-many fashion in the Ontology, what is the behavior when objects are removed?

For example, let’s say `Alice` is linked to both `University A` and `University B` (undergrad and grad school), and `Bob` is linked to `University A` and `University C`.

If I delete `Alice` from the Ontology, e.g. in Typescript via `<AliceObject>.delete();`, what happens to the links between `Alice` and `University A`, and `University B`? Are the links automatically removed as well, or do they persist?

If one or both objects in a many-to-many link are already deleted from the Ontology, is there any way (in Typescript) to delete the ghost links?
