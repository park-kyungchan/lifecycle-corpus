---
title: "Automatically redirecting users to updated Workshop module"
source_url: "https://community.palantir.com/t/298"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a9c8d23d538caedbd8f7a4d1ae8ca147205b306d112a2ee91a094ead050e94cc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# Automatically redirecting users to updated Workshop module

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:45:25.837Z updated=2024-05-31T15:45:25.837Z -->

I have a number of end-users who are only given application-level access, primarily to access a Workshop application via Carbon.

Some users have been bookmarking a specific Workshop application on their browsers, but unfortunately these links are soon to become outdated as we refactor our Marketplace deployment setup and deploy our use case into a Workshop module with a separate RID.

Is there any way I can setup an automatic redirect for users who have bookmarked the old Workshop module so that they can access the updated Workshop module instead?

Failing which we’d probably have to setup a button with some text to ask users to navigate to the new application page themselves, which isn’t as elegant.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-31T15:53:13.623Z updated=2024-05-31T15:53:13.623Z -->

I am assuming the current users are using a url that is /view/latest/ and not pinned to a specific version in which case you can consider updating the old workshop to have an embedded workshop widget in it which will point to the new Workshop application. Make sure page header is off and there is no padding and it will look identical to if you went to the new app directly.

Additionally, as you mentioned you can also add a popup to inform the users the link has changed and a button to redirect them which will allow them to bookmark the new version.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-31T15:56:52.820Z updated=2024-05-31T15:56:52.820Z -->

Great idea! Are there any performance/functionality drawbacks to be aware of when embedding Workshops as such? (especially when the embedded Workshops also have further embedded Workshops…)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-31T16:11:42.159Z updated=2024-05-31T16:11:42.159Z -->

Not to the best of my knowledge. You should be fine.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-05-31T18:41:38.419Z updated=2024-05-31T18:41:38.419Z -->

The embedded Workshop module will not begin loading until the lightweight “wrapper” Workshop module loads, so there is some additional latency for each level of Workshop embedded module nesting.

Otherwise, there is no way currently to do something like deprecate a Workshop module and have it automatically redirect, but using embedded modules as mentioned seems like a good way to support this.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-04-10T14:38:39.747Z updated=2025-04-10T14:38:39.747Z -->

> you can consider updating the old workshop to have an embedded workshop widget in it which will point to the new Workshop application

We recently documented this use case here: https://www.palantir.com/docs/foundry/workshop/embedding-workshop-modules-overview/#in-place-replacement-of-a-workshop-module
