---
title: "How to get all repository RIDs on a given Foundry enrollment?"
source_url: "https://community.palantir.com/t/4169"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0cb67b26d49970a55e692edd6c9f546bff71ca3ab91dab171b9e7750aa9e8980"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to get all repository RIDs on a given Foundry enrollment?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-10T11:14:45.991Z updated=2025-06-10T11:14:45.991Z -->

I would like to get a list of all repository RIDs of a given Foundry enrollment. How can I get such list ? Maybe via Audit logs ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-06-10T11:16:09.655Z updated=2025-06-10T11:16:09.655Z -->

You can create an audit logs dataset there:

https://www.palantir.com/docs/foundry/security/audit-logs-overview

Note that the audit logs might take some time before being populated (e.g. 12h).

Once you have the audit logs dataset, you can look for the `REGISTER_RESOURCE` events as it gets you all resources created in Foundry. You can then regex to filter only for the code repositories RIDs.
