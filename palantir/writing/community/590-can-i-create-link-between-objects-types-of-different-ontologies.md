---
title: "Can I create Link between Objects Types of different Ontologies?"
source_url: "https://community.palantir.com/t/590"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "06fb2487204cc9fc8643e6bc74a4cdefcd90b2a4f7ee31540f2572d8057fdc26"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Can I create Link between Objects Types of different Ontologies?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-01T11:14:23.983Z updated=2024-07-01T11:14:23.983Z -->

I have multiple organizations, each with their own ontology, in particular a central one and multiple dedicated ones.

I want to create objects in one dedicated org/Ontology which would then have a link to the central org/Ontology.

Is it possible to have link between Objects of different Ontologies ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-30T16:02:22.898Z updated=2024-07-30T16:02:22.898Z -->

At the moment, no there is no way to do this. But we are tracking this as a feature request

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-08-29T14:09:50.201Z updated=2024-08-29T14:09:50.201Z -->

Hey - a workaround that I’ve done is to “fake link” the object types.  Ie, instead of using search arounds, you can just filter by the primary/foreign.

For example, if object type A has a property that represents the PK of object type B, and you want to perform a search around from object set B to object set A, you can instead just filter object set A on its foreign key property, using the primary keys from object set B.
