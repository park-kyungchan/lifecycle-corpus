---
title: "Editing Objects from Different Ontologies Using Actions"
source_url: "https://community.palantir.com/t/650"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c8519ce3792f161d660dfd039e7936bbf47544201773b3277b514b9c0b097611"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Editing Objects from Different Ontologies Using Actions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-08T20:26:39.327Z updated=2024-07-08T20:26:39.327Z -->

I’m trying to understand if it’s possible to edit an object from a different Ontology using an action without involving a transform. The documentation suggests that Actions can be used to edit objects but doesn’t specify any restrictions regarding the ontology of the objects. Can anyone clarify or provide guidance on this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-09T05:49:51.389Z updated=2024-07-09T05:49:51.389Z -->

There are no plans to support action types which produce edits for objects  in another ontology. The action type should either be moved to the same ontology as the object type, or both the action type and the object type should be moved to a shared ontology if the reason for separating them to different ontologies is related to namespace/organization permissions.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-09T14:08:44.264Z updated=2024-07-09T14:08:44.264Z -->

I assumed, but wanted to check. Thank you!
