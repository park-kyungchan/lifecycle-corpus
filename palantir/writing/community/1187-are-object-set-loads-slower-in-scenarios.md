---
title: "Are Object Set loads slower in Scenarios?"
source_url: "https://community.palantir.com/t/1187"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b9e2cee55de2e584ef3bc1315f6d1069678e56a5ee1239e01decdfed834bd296"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Are Object Set loads slower in Scenarios?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-30T12:42:12.598Z updated=2024-08-30T12:42:12.598Z -->

We have developed an ontology edit function that runs fine when not in a scenario, but non-determinisitcally times out when being executed in a scenario. The functions are heavily reliant on object set loads. I was wondering if loads are slower in a scenario than in the normal ontology?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-04T15:01:49.717Z updated=2024-09-04T15:01:49.717Z -->

Yes, with the current architecture scenarios may be slower, as every scenario change has to be applied onto the selected objects, so performance depends on the amount of changes from the main branch your scenario has on the loaded objects. This may be optimized in the future as we consider more solutions
