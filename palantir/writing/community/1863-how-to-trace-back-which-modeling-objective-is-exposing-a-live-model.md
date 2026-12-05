---
title: "How to trace back which Modeling Objective is exposing a live model?"
source_url: "https://community.palantir.com/t/1863"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9658de448eead55a1126191cbeeaf78be90600a765bae369e9368adda51e2712"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to trace back which Modeling Objective is exposing a live model?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-13T09:13:48.393Z updated=2024-11-13T09:13:48.393Z -->

I have some code that performs an API Call to a live modeling endpoint (e.g. `ri.foundry-ml-live.main.live-deployment.aaaa-bbb-ccc-ddd-eeee`).

I would like to know which Modeling Objective on my Foundry Enrollment it is calling.

Is there a way for me to move from this RID to the relevant Modeling Objective Live Deployment ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-13T14:59:05.123Z updated=2024-11-13T14:59:05.123Z -->

You could make a call to compass to get the parent rid of the live deployment (which is the modeling objective)
