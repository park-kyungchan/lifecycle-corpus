---
title: "Understanding the impact on user edits when migrating to Object Storage V2"
source_url: "https://community.palantir.com/t/2460"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3ea4fb22f3c6afa36bc9e85839555562ecd8b051b0fde9f7d3486c680528ffcc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Understanding the impact on user edits when migrating to Object Storage V2

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-08T05:16:28.715Z updated=2025-01-08T05:21:48.442Z -->

Hi, when migrating an object type with edits from OSv1 → 2, the wizard says *I acknowledge that when migrating to Object Storage V2 history of user edits (Actions) will not be preserved except for Action Logs.*

What does this mean exactly. Is this correct?:

- Edits history (The Phonograph record of who made changes to objects and when) will not be migrated,.

- The edits themselves (the changes users have made to objects) will be migrated.

- Action log objects won’t be impacted since they are a separate object type.

Thank you!

[![image (16)](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fdc2a29aea066e7fae80d50e84c7e72b1eb10774_2_690x273.png)image (16)803×318 29.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fdc2a29aea066e7fae80d50e84c7e72b1eb10774.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-08T10:41:30.601Z updated=2025-01-08T10:41:30.601Z -->

Your understanding here is correct. It’s only the history (Who made changes, when did they make changes, and older values) that are not preserved.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-08T22:52:46.137Z updated=2025-01-08T22:52:46.137Z -->

Thank you both for the help!
