---
title: "How can I manually add a user to an organization?"
source_url: "https://community.palantir.com/t/117"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5da07779d778c41e292fdb9de62a36b446c932dc4a5840c181bd3d6daa3be1a4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I manually add a user to an organization?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-17T14:51:22.762Z updated=2024-04-17T14:51:22.762Z -->

I am syncing user accounts from an authentication provider, but I want to add users to an organization manually (and not based on a rule  or a user attribute). Is there a way? if so, how?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-18T08:07:30.874Z updated=2024-04-18T08:07:30.874Z -->

You should be able to add users as guest to the organization you want them to be able to access in `(bottom left) Settings > Organization > Guest`.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/bc89dd0a41bbf675e0c45cff5da6f1ef97e1c74b_2_690x221.png)image902×289 25.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/bc89dd0a41bbf675e0c45cff5da6f1ef97e1c74b.png)

From [docs](https://www.palantir.com/docs/foundry/security/orgs-and-namespaces/#overview): `Every user is a member of only one Organization, but can be a guest member of multiple Organizations.`

Note: This might move to Control Panel in the future.
