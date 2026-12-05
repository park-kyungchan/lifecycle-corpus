---
title: "Compute module - Are resource queues affecting replicas spin-up?"
source_url: "https://community.palantir.com/t/4083"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cb4de0a7647a905f79eb5afd1d4e54906627c254f0384b5bea621e6b41fd3bd8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Compute module - Are resource queues affecting replicas spin-up?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-03T09:36:27.736Z updated=2025-06-03T09:36:27.736Z -->

When I launch a compute module, replicas are starting. Per the docs, the startup time seems to be potentially affected by the size of the resources requested, etc.

https://www.palantir.com/docs/foundry/compute-modules/debugging

However, is the load on the current Foundry enrollment as well affecting those times ? Are compute modules replicas spin up times affected by resources queues ?

https://www.palantir.com/docs/foundry/resource-management/resource-queues
