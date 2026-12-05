---
title: "AIP Agent - How to store session rids for \"investigating reasoning\"?"
source_url: "https://community.palantir.com/t/4360"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5241c86aaad3b9ffc8cb48a77e41c205473c46f19490c0ffec99a77628e7bb81"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# AIP Agent - How to store session rids for "investigating reasoning"?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-01T15:18:04.678Z updated=2025-07-01T15:18:04.678Z -->

I have an agent.

I want to investigate the reasoning of this agent from Workshop, to give transparency to end users.

It seems I can pass the “session_rid” of a given session to get show the “trace of the agent”.

However, how can I capture this session rid ? Should the agent log it directly ? Should the thing calling the agent function store it (e.g. via action ?) ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-01T16:41:25.631Z updated=2025-07-01T16:41:45.891Z -->

Hey @user, you should be able to see the agent reasoning directly in Workshop if you turn on show reasoning toggle in the Interactive Widget.

If the session is not from Workshop, we recently released a new feature (release note coming!) where you can toggle on viewing all usages of an agent in Agent Studio View Mode and the Interactive Widget. That means you won’t need to store this sessionRid if the session is created outside the given Workshop, let’s say via the platform APIs or agent as function.

[![CleanShot 2025-07-01 at 12.37.47@2x](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5acad6bf4afc5213e49fc5ba27617916b63257a4_2_682x500.png)CleanShot 2025-07-01 at 12.37.47@2x3304×2420 307 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5acad6bf4afc5213e49fc5ba27617916b63257a4.png)

[![CleanShot 2025-07-01 at 12.39.40@2x](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1656ce3494a2058cf48d2fb926a901132aca5b76_2_456x500.jpeg)CleanShot 2025-07-01 at 12.39.40@2x1039×1138 172 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1656ce3494a2058cf48d2fb926a901132aca5b76.jpeg)

If you didn’t want to use this new feature, my suggestion would be to store in an object and to grab the sessionRid from the agent as function, platform APIs, or the variable in Workshop.
