---
title: "Find the Object Type from an Object Type RID"
source_url: "https://community.palantir.com/t/329"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "73972ac7463f860b88d7824690fab2f316d64cef1296c762479c79799e75d863"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Find the Object Type from an Object Type RID

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-04T10:37:09.627Z updated=2024-06-04T11:35:59.158Z -->

I have an object type rid (e.g. `ri.ontology.main.object-type....` ) and I want to find which Object Type this refers to.

I don’t know which Ontology it is in nor I have previous knowledge about which Object Type it is. I just know this Object Type exists on my Foundry enrollment.

How can I find which Object Type this Object Type RID refers to ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-04T11:04:59.340Z updated=2024-06-04T11:05:20.069Z -->

If all you have is an object type rid: `ri.ontology.main.object-type....`, there are two ways to figure out which Object type this belongs to through the UI.

1. In the ontology manager, paste in the `rid` in the search field. This will search for the object type rid in the ontology that is open.

2. If you have multiple ontologies in your enrollment, you can ensure you can navigate directly through to the object type, by navigating to the link `ontology/object-type-rid/ri.ontology.main.object-type......` (In order for this to work, you need to not have any staged edits in the Ontology Manager). This will then switch the ontology if necessary and open the corresponding object type view.
