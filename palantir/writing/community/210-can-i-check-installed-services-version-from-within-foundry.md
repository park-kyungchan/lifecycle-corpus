---
title: "Can I check installed services version from within Foundry?"
source_url: "https://community.palantir.com/t/210"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "003b659d42c42e4dd67f59bc9f629c55b5a315faad5b377d3e08c5af03968076"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I check installed services version from within Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-08T20:21:19.507Z updated=2024-05-08T20:21:19.507Z -->

I would like to find version numbers of some Foundry services from within Foundry or using Foundry APIs. Is it possible?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-05-09T11:06:56.407Z updated=2024-05-09T11:06:56.407Z -->

It is not possible to find version numbers of Foundry services from within Foundry or by hitting APIs - this is not something exposed to end-users. Version numbers of underlying micro-services are implicitly treated as implementation details and are not exposed to end-users which is a commonly followed paradigm in SaaS offerings.
