---
title: "Will a de-indexed Object Type get deleted?"
source_url: "https://community.palantir.com/t/2571"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "31c09090dc4738b5f5a669d78c6abdaabe483a3e8315ac8b1e50e57223ce3204"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Will a de-indexed Object Type get deleted?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-17T11:51:44.781Z updated=2025-01-17T11:51:44.781Z -->

I have a **large** Object Type that’s temporarily out of use. I’d like to de-index it to save on indexed storage, however, I don’t want to lose all the metadata associated with the Object Type. (It’s also in OSv1.) I don’t care about edits.

If I de-index my Object Type, will Foundry automatically delete the Object Type definition too?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-17T11:54:58.392Z updated=2025-01-17T11:55:10.830Z -->

At the moment, object types do not get automatically deleted, regardless of indexation status.

However, for clarity, deindexed object types will show up in Ontology Cleanup and you may be recommended to delete them over there.
