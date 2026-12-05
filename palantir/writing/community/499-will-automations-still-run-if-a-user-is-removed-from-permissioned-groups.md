---
title: "Will Automations still run if a user is removed from permissioned groups?"
source_url: "https://community.palantir.com/t/499"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "413380bf342c2353421bf9808b107f49b6d12be7b37d6e7ecbcd762e1afc6e41"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Will Automations still run if a user is removed from permissioned groups?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-24T22:28:35.924Z updated=2024-06-24T22:28:35.924Z -->

We have a notification system that a user set-up on our platform.  If we remove them from heavily-permissioned groups on the platform, will their automation still run with the same expectations?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-25T14:05:23.035Z updated=2024-06-25T14:05:23.035Z -->

If using automate’s “notification effect”, then notifications are sent on behalf of each recipient, so the automation will still run

If using a “logic effect” or an “action effect”, then the automation will not run as those effects will be run on behalf of the owner
