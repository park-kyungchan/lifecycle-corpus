---
title: "Identity Transform Build Fails - Module died. Exit reason: MODULE_UNREACHABLE"
source_url: "https://community.palantir.com/t/1249"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cb00d2d51a459d1e75dca95ffc0b78d74044e07d95c9eec50efbbbd5a613bff2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Identity Transform Build Fails - Module died. Exit reason: MODULE_UNREACHABLE

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-09T20:36:27.581Z updated=2024-09-09T20:36:27.581Z -->

Hi there,

I have an identity transform to keep an extra copy of materializations that is failing with the error:

```
Module died. Exit reason: UNKNOWN_REASON.

Message not helpful?
The driver running the job crashed, ran out of memory, was terminated, or otherwise became unresponsive while it was running; try rebuilding, and if the problem persists, try increasing driver memory. The exit reason for the crash was UNKNOWN_REASON.

```

I added an advanced compute profile which bumps the driver memory to Large, but I still am not seeing a difference. Is there something else I should bump? How can I get approval for an extra large driver memory profile? Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-10T19:52:08.251Z updated=2024-09-10T20:00:43.384Z -->

Hey, hard for us to debug something like this from a community forum perspective. If this is blocking and you have access, please file a ticket for tracking! I think there’s a special group you need to be in to be able to access the extra large compute profiles - something like `spark-profile-admins`.
