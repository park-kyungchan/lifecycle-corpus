---
title: "Is it possible to hide the Palantir logo in a Developer Console application \"authorization screen\"?"
source_url: "https://community.palantir.com/t/6449"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-04-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a507e271a54e92160f4287cfda4a0e8810cf062e3ca7e2d092ac0f53c94d769a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 7 regular posts); usernames omitted."
---
# Is it possible to hide the Palantir logo in a Developer Console application "authorization screen"?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-04-20T13:32:30.937Z updated=2026-04-24T08:22:07.135Z -->

Is it possible to change or remove the Palantir logo in Developer console authorization screen ?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e7a520cf1e41740f84f29a33d832ba8b16e971ff_2_492x500.png)image738×750 63.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e7a520cf1e41740f84f29a33d832ba8b16e971ff.png)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-04-20T13:33:04.296Z updated=2026-04-20T13:33:04.296Z -->

This customization is done via `Control Panel > Authentication > Host Management`, where you can set a custom logo and title for the login screen for a specific host/domain.

See [Foundry Authentication Host Settings](https://www.palantir.com/docs/foundry/authentication/host-settings/).

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-04-24T08:23:37.697Z updated=2026-04-24T08:23:37.697Z -->

Let me double check. In any case, this is possible to disable this screen fully for a range of users (so that they never see this screen and it is authorized by default for them).

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2026-04-28T08:38:12.385Z updated=2026-04-28T08:38:32.576Z -->

This is the option for users to not see this screen at all

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1b0a0116042bb0f97e18315e1ee02c2e0b039d3d_2_690x142.png)image773×160 9.28 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1b0a0116042bb0f97e18315e1ee02c2e0b039d3d.png)

From : https://palantir.com/docs/foundry/developer-console/how-to-create-backend-service-app-different-org
