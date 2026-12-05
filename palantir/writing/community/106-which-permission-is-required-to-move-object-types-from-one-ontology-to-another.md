---
title: "Which permission is required to move Object Types from one Ontology to another?"
source_url: "https://community.palantir.com/t/106"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "20a7d7dcf10fb0a7692df15b9f4899fcb49d86b087115d8b456c6f94d0b80cab"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Which permission is required to move Object Types from one Ontology to another?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-17T07:47:57.310Z updated=2024-04-17T07:47:57.310Z -->

I’m trying to move Objects Types from one Ontology to another, following [this documentation](https://www.palantir.com/docs/foundry/ontologies/ontology-migration/).

I face a “OntologyMetadata:PermissionDenied”. Which permission am I missing ? Which permission is required ?

`An error (OntologyMetadata:PermissionDenied) occurred with this request (error id: xxx). operations: {ri.foundry.main.dataset.xxx=[ontology:use-datasource] ... `

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-17T07:49:30.982Z updated=2024-04-17T07:49:30.982Z -->

You need to be at least Editor on the backing dataset(s) or restricted view(s) of the Object Type you are trying to migrate from one Ontology to another.

You should also consider that not only the Object Type is moved from an Ontology to another, but also the Functions, Actions, etc. which might require additional permissions.
