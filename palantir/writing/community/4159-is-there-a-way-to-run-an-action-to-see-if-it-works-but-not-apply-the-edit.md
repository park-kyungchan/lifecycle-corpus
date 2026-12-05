---
title: "Is there a way to run an action to see if it works, but not apply the edit?"
source_url: "https://community.palantir.com/t/4159"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d067c33106e43a5e8a7142019ff7600e5b73a1623940c103817fe72f5413f618"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there a way to run an action to see if it works, but not apply the edit?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-09T15:53:40.656Z updated=2025-06-09T15:54:15.984Z -->

I want to call an action, but not immediately.

I want to call it at a later point by inserting it into a backlog, which will be processed when a time is is reached.

When the time is right, i want the action to run.

Is it possible to test the action now and see if the inputs are valid, and execute the action later on using automate?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-09T15:59:34.634Z updated=2025-06-09T15:59:34.634Z -->

One can use this API to validate if the action is valid:

https://palantir.com/docs/foundry/api/v1/ontology-resources/actions/validate-action/
