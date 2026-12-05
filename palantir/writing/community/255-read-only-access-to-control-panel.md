---
title: "Read-only access to Control Panel"
source_url: "https://community.palantir.com/t/255"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b29658ff7c45fba6e096cd9ca68380dc77adf38310674de3aae75e0dc0ccb85d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Read-only access to Control Panel

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-22T00:51:20.120Z updated=2024-05-22T00:51:20.120Z -->

How should a user be granted read-only access to Control Panel? This is a power user who would benefit from knowing what configurations are available and to what they are currently set.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-22T14:15:42.074Z updated=2024-05-22T15:30:49.246Z -->

You could grant them the **Enrollment Settings Viewer** role under the Enrollment Permissions tab in Control Panel. This would allow them to view those enrollment settings that support read-only access. There’s also an **Organization Settings Viewer** role at the organization permissions level. However, please note that both of these roles are currently still under development.

To learn more about roles, you can take a look at the [Palantir documentation for enrollment and organizational permissions](https://www.palantir.com/docs/foundry/administration/enrollments-and-organizations-permissions/).
