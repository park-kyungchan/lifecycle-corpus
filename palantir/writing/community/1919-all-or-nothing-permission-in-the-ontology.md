---
title: "All or nothing permission in the ontology"
source_url: "https://community.palantir.com/t/1919"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b7e3d93f10c359f4312e0651b991e289767f59c0920546e5e20b4b2df59968a5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# All or nothing permission in the ontology

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-18T21:31:52.142Z updated=2024-11-18T21:31:52.142Z -->

hello, is it possible to prevent users from being able to see the existence of object types? we only want certain groups within the organisation to have access to certain object type groups. we have the projects locked down by markings so the groups can only see the project they have access too but we want that all or nothing access propagated to the ontology

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-18T21:56:40.661Z updated=2024-11-18T21:56:40.661Z -->

you need to create a seprate ontology with an org marking

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-19T14:31:02.958Z updated=2024-11-19T14:31:02.958Z -->

This is currently not possible in the first class way. In the future, we plan to allow to optionally propagate markings from projects to ontology resources to hide sensitive resources.

However, this will be an optional opt-in behavior, because our stance is that generally full discoverability is desirable, leads to more usable ontology and  prevents accidental duplication of ontology resources.
