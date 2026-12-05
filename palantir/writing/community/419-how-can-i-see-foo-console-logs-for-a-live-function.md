---
title: "How can I see FOO console logs for a live function?"
source_url: "https://community.palantir.com/t/419"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "49fe7f1ac4c51770c5095e7e9e19573ec8dab2ca17966c490903b978a8618539"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# How can I see FOO console logs for a live function?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-12T08:27:44.522Z updated=2024-06-12T08:27:44.522Z -->

Is there a way to see the console logs of a function on objects from the frontend where this function is triggered? Ie in browser inspect console tab?

Reason I’m asking is that my function in the live preview has a timeout limit of 60s, while the published function has the limit of 300s. We’d like to evaluate what’s happening outside of the 60s mark, which currently we don’t see in live preview.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-12T13:21:34.907Z updated=2024-06-12T13:21:34.907Z -->

Through most applications, execution requests will not return any debug logs.

If you execute the published Function in the functions helper in Code Repositories (the tab next to Live Preview), that will return debug logs and also respect any timeout overrides.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-12T14:05:43.095Z updated=2024-06-12T14:05:43.095Z -->

Amazing, thanks Jed!

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-04-04T14:26:40.116Z updated=2025-04-04T14:26:40.116Z -->

Hi @user, @user,

Unfortunately its not possible to add any persistent telemetry to Functions at the moment. We are keenly aware of the gap here and it is something we’re working toward addressing – however I’m unable to share any timelines or details of what that might look like at the moment.
