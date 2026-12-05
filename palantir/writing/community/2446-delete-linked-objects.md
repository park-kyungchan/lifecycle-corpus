---
title: "Delete linked objects"
source_url: "https://community.palantir.com/t/2446"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9876f768d0fee72553c4f4912721948d6e8f78701b21bf964a7363fdceb2d946"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Delete linked objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-06T22:47:25.763Z updated=2025-01-06T22:47:25.763Z -->

What is the best way to delete linked objects? I have two linked object sets, one is labels, and the other is label_rules . Each label can have many rules. I want that if a user deletes a label, all the rules linked to that label are also deleted automatically.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-06T22:50:31.166Z updated=2025-01-06T22:50:31.166Z -->

1. This is currently not supported as a feature in the ontology manager app.

2. The cleaning of stale links is also not done automatically by Object Storage v2, as explained in this [thread](https://community.palantir.com/t/do-many-to-many-writeback-datasets-remove-stale-links-i-e-ones-where-one-of-the-objects-is-deleted/1688)

3. It seems like the best way to do this is to write a FoO to delete the linked label_rules and then add that as part of the action that deletes labels.
