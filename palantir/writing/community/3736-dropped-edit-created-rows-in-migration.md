---
title: "Dropped edit-created rows in migration"
source_url: "https://community.palantir.com/t/3736"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e40642f95d79d7b33c7579bb7a0763423788fa8c34bf0a0e72dc6e0536e6ac6f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dropped edit-created rows in migration

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-30T19:32:43.704Z updated=2025-04-30T19:32:43.704Z -->

We recently chose move edits in a migration where we changed the backing datasource. The edits persisted for objects that exist in the new datasource, but objects that were created via edits disappeared.

Is there anyway to restore those objects? What is the intended behavior of the move edits selection in the Migration tab?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-01T13:05:16.692Z updated=2025-05-01T13:05:16.692Z -->

> Is there anyway to restore those objects?

You can revert ontology modifications through ontology manager within certain timeframe (~ days).  See “Revert Migration” in [docs](https://www.palantir.com/docs/foundry/object-edits/schema-migrations) on how to go about it.

> What is the intended behavior of the move edits selection in the Migration tab?

Edits should not be dropped in this case and should be moved over. Can you share more specific details on how you evolved your object type?
