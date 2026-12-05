---
title: "Move project from one Namespace to another"
source_url: "https://community.palantir.com/t/215"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7ba0ea012bf54d52130299f59b2dc4ae223184785a053af336fc1862faf30f5a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Move project from one Namespace to another

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-10T08:41:48.597Z updated=2024-05-10T08:41:48.597Z -->

Is it possible to move an entire project from one namespace to another namespace? And if so, what are the prerequisites? What roles / permissions are needed? Is it possible via the UI or via the API only?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-15T09:18:27.169Z updated=2024-05-15T09:45:48.802Z -->

Within namespaces that use the same File System and Role Set, this is possible in the API only, using the same API as moving resources. This requires you to have permission to create projects in the destination namespace, and an owner-like role on the project being moved.

It’s not possible to move projects between namespaces that use different File Systems (usually meaning they are owned by different Enrollments) or Role Sets though.

---

<!-- post 3 group=Palantirians admin=True moderator=False created=2024-08-16T15:26:24.191Z updated=2024-08-16T15:26:24.191Z -->

Just to add to this. The API call looks something like this.

```
 curl -XPOST "$STACK_URL/compass/api/folders/<NAMESPACE_RID>/children" \
 	-H "Authorization: Bearer $TOKEN" \
 	-H "Content-type: application/json" \
 	--data-binary '{"children": ["<PROJ_RID>"]}'

```

This is an internal API, so it may change in the future.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-06-03T13:12:06.223Z updated=2025-06-03T13:12:06.223Z -->

And for record, you need to be editor on the namespace (now called “Space”). To do so, go in Control Panel, find the list of spaces, and go in “View” of the relevant space. You can add users with specific roles there.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0643b2bccaaacff110a21a2567223cc1e6fb4cb5_2_689x308.png)image1223×546 19.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0643b2bccaaacff110a21a2567223cc1e6fb4cb5.png)
