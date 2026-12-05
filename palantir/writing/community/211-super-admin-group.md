---
title: "Super Admin Group"
source_url: "https://community.palantir.com/t/211"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8e5fde2d33474f8cfbc192f30d64cce5f7359c09ab43e927cadc1e3941d1e4dc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Super Admin Group

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-08T20:53:39.830Z updated=2024-05-08T20:53:39.830Z -->

is there any way to give a group the manage membership permission for an org, but prohibit them from managing the membership of the admin group? I want the admin group to only be managed by a super-admin group. The super admin group would be able to manage the admin list as well as some additional things like network ingress/egress, etc. (they’re given the enrollment admin role essentially).

basically if there’s some way to configure a “default” group that automatically has manage membership permissions unless its explicitly ungranted

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-09T09:21:45.999Z updated=2024-05-09T09:21:45.999Z -->

No, there’s no way to grant manage on “all groups except x” for foundry managed groups. However, groups that are managed by the Identity Provider (such as Microsoft Entra or Okta) are not affected by this permission, so you could create the super admin group in the identity provider and manage membership there rather than in Foundry.
