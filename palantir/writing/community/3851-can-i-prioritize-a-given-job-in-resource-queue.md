---
title: "Can I prioritize a given job in Resource Queue?"
source_url: "https://community.palantir.com/t/3851"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3cd6fcaa568120fe29a800af5155ae98a10917b1ec36b044d944bc420fa2d200"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I prioritize a given job in Resource Queue?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-13T13:01:46.641Z updated=2025-05-13T13:02:49.329Z -->

Resources queues let me prioritize pipeline builds thats are on specific branches or in particular projects, by creating a new resource queue for this particular project.

Is it possible to prioritize a given job/build within a project folder ?

https://www.palantir.com/docs/foundry/resource-management/resource-queues

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-05-13T13:02:11.052Z updated=2025-05-13T13:02:11.052Z -->

No this is not possible at the moment.

You can put this build/transform in a dedicated project and create a resource queue for this project, as a workaround.
