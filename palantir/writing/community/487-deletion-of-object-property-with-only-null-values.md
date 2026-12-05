---
title: "Deletion of object property with only null values"
source_url: "https://community.palantir.com/t/487"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2f078ac9732000823161fabe80e2d20d288750023b9d27be9cc3975832eadbb6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Deletion of object property with only null values

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-21T13:41:06.092Z updated=2024-06-21T13:41:06.092Z -->

We have an object type in OSv2 with properties backed by an empty dataset and all the objects are created by users. There are two properties which have never gotten any values when the objects were created, and the question revolves around deleting these properties. Are these properties considered “edited” when it comes to deletion? Docs state “Deleting properties or making schema changes to properties that have never received user edits” for non-breaking schema changes.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-21T23:35:23.854Z updated=2024-06-21T23:35:23.854Z -->

I’m not 100% sure whether creating a new object with a value of null for a property counts as an “edit” to that property (I *believe* not), but since you’re on Object Storage V2, it doesn’t really matter - even if this were hypothetically considered a “breaking” change, you could just configure “drop all property edits” as the schema migration and all should be good.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-26T07:06:16.779Z updated=2024-06-26T07:06:16.779Z -->

If trying to delete this property through the Ontology Manager, the app will tell you whether it considers this property to have received edits. In the `Migrations` tab in the save dialog, they will be grouped under `Properties with edits` or `Properties without edits` respectively.
