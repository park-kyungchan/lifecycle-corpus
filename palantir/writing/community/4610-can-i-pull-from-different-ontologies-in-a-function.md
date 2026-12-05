---
title: "Can I pull from different ontologies in a function?"
source_url: "https://community.palantir.com/t/4610"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b53275eb142350cf00bc61d209dc98b221979ec8dede463273e611541c4ae0f1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I pull from different ontologies in a function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-28T17:18:02.920Z updated=2025-07-28T17:18:02.920Z -->

I have a function that I would like to operate on object types of different ontologies (internal object types as well as external object types).

How can I have a foundry function that read/write object types of different ontologies at the same time ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-29T13:11:09.044Z updated=2025-07-29T13:11:09.044Z -->

Hi, unfortunately there is not a way to interact with multiple different ontologies in the same repo. A potential workaround to this would be to publish a function in a separate repo that interacts with objects of one ontology and then create another repo that interacts with the other ontology and import your published function so that you can do both.
