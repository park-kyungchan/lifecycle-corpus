---
title: "Object Type Property Precise Usage identification"
source_url: "https://community.palantir.com/t/6678"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-05-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e570b29ef697537244ac0d75ce2695e31123f878081a521c5503e60bd4d4bf25"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Object Type Property Precise Usage identification

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-05-28T18:38:52.341Z updated=2026-05-28T18:38:52.341Z -->

Hi team, I have some bloated ontology objects that I am trying to slim the number of properties down. I tried using workflow lineage but it seems like workflow lineage indicates that a property has a usage even if its not directly being used but the object type its on is being used in someway (for example: a function used the object type for other properties and it shows up as having a dependence on this property in workflow lineage). Anyone have any ideas what an effective way would be to identify precisely where a given property of an object is being used? I was thinking of creating a global branch, deleting a property and trying to see what breaks but the last part isnt so easy as well.
