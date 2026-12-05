---
title: "SSE (Server Sent Events) in OSDK? How to receive real time updates from the Ontology?"
source_url: "https://community.palantir.com/t/5462"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7de6afdc6d9af4c2c2a0e1a2b57ac453439b5eb52c23c63514b440c89179d688"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# SSE (Server Sent Events) in OSDK? How to receive real time updates from the Ontology?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-17T08:05:03.161Z updated=2025-11-17T08:06:30.473Z -->

I would like to subscribe to events from Foundry in OSDK. How can I configure this ? Is there an SSE implementation in OSDK ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-17T08:05:06.725Z updated=2025-11-17T08:05:06.725Z -->

It is possible to subscribe to events when objects in a specific objects set are updated. This allows to receive real time updates about changes to objects in your Ontology: creation, editing and deletion of objects.

See https://www.palantir.com/docs/foundry/ontology-sdk/typescript-subscriptions

You should also have documentation built-in your Developer Console application, which generated the OSDK.
