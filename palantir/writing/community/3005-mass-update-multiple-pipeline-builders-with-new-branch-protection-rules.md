---
title: "Mass update multiple pipeline builders with new branch protection rules"
source_url: "https://community.palantir.com/t/3005"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1acce0e3f521438b90fd13f1600cc0ad0d5ca67627d9d4cb677eb3a7fac5128c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Mass update multiple pipeline builders with new branch protection rules

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-26T21:06:48.093Z updated=2025-02-26T21:06:48.093Z -->

We’re looking to productionize a workflow and want to create branch protection for 20-30 pipeline builders.

Wondering if there’s a way to mass implement branch protection on the project level.

Curious if anyone had a similar problem and how they solved it.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-27T16:29:01.804Z updated=2025-02-27T16:29:01.804Z -->

Hey @user, our team recently added a setting to Control Panel that allows administrators to default protect all Main branches for Builder pipelines in their enrollment. That setting isn’t project-level and doesn’t currently support higher-level branch protection settings, like needing specific proposal approvers.
