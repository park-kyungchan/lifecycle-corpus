---
title: "In which filesystem are User folders stored?"
source_url: "https://community.palantir.com/t/216"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3e32e526280b15121b89722305560f926e555f8bc3503267a3030d41bd7f6e18"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# In which filesystem are User folders stored?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-10T10:24:29.838Z updated=2024-05-10T10:29:22.682Z -->

In my Foundry environment, we have personal User folders, which are stored in the “Users” namespace.

Sometimes I want to move resources from my personal folder to a shared project. Currently I am unable to do this because the Project is stored on a different file system to my personal folder.

I want to understand which filesystem is used to store personal folders. From the screenshot below, these are not visible.

How can i view this and configure this as an admin?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/778f14df28d66dc68cfa9861478beaf9c28d59fb_2_331x500.png)image833×1257 89.2 KB](https://canada1.discourse-cdn.com/palantir/original/1X/778f14df28d66dc68cfa9861478beaf9c28d59fb.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-10T10:31:18.205Z updated=2024-05-10T10:31:18.205Z -->

Home folders are stored on the default file system for the organization that the user belongs to, and this cannot be configured.
