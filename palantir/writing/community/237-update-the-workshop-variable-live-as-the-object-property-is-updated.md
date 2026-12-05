---
title: "Update the Workshop variable live as the Object property is updated"
source_url: "https://community.palantir.com/t/237"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "807075116ebd4e908831fbd26cb7da1308aed8daba744cb323e1caf37898ca72"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Update the Workshop variable live as the Object property is updated

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-16T13:12:26.445Z updated=2024-05-16T13:12:26.445Z -->

We want to make our Workshop dynamic. There’s a button to create an Object, and as the object gets created it triggers an automation which updates states of other objects. The initial object states are loaded when the page gets loaded, and they’re saved in a variable. However, we’d like to automatically change these states in the Workshop as the automation changes them in the Ontology. Is it possible and if so, how?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-16T13:47:46.182Z updated=2024-05-16T13:47:46.182Z -->

The [auto-refresh](https://www.palantir.com/docs/foundry/workshop/auto-refresh/) feature of workshop should be exactly what you need I think
