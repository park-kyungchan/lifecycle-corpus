---
title: "User Activity Session"
source_url: "https://community.palantir.com/t/228"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "69c94ef4bcfb16cd88c3772892e72d1b98fdaee51866e2d7147c66c7959d56d0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# User Activity Session

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-14T12:54:11.897Z updated=2024-05-14T12:54:11.897Z -->

Can we change the length of time a user’s session stays active (i.e. how long before foundry logs them out and requires re-authentication)?

I found these docs ([https://www.palantir.com/docs/foundry/security/single-sign-on-security](https://www.palantir.com/docs/foundry/security/single-sign-on-security)) but is there a way to configure this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-14T13:15:35.474Z updated=2024-05-14T13:15:35.474Z -->

No, session lifetimes are not configurable.

There are a couple reasons for this:

- We require regular authentications to ensure that user information stays up-to-date with the backing identity provider.

- Long-lived tokens are security risk. We could mitigate this risk using short-lived tokens with a refresh mechanism, but that’s simply not how sessions are implemented today.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-05-09T10:27:34.777Z updated=2025-05-09T10:27:34.777Z -->

How is that different from this config in Control Panel?

[![Screenshot 2025-05-09 at 11.27.21 AM](https://canada1.discourse-cdn.com/palantir/original/2X/a/a4c0155475ae900dddfe57cebb6757f0e020939d.png)Screenshot 2025-05-09 at 11.27.21 AM788×181 14 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a4c0155475ae900dddfe57cebb6757f0e020939d.png)

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-05-09T12:03:26.919Z updated=2025-05-09T12:03:26.919Z -->

The user inactivity timeout is a feature that will invalidate your session earlier than it’s expiration if we detect that there is no user activity for the specified duration of time.
