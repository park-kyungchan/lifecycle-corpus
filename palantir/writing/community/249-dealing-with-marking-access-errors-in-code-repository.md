---
title: "Dealing with marking access errors in Code Repository"
source_url: "https://community.palantir.com/t/249"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "616d582e73f0606016576319a12336d9900e54a241f59581dc3e084dfea11f58"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dealing with marking access errors in Code Repository

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-20T16:40:58.314Z updated=2024-05-20T16:59:29.773Z -->

I have run into the marking access error “You are unable to update logic due to missing permissions on markings for inputs” in their Code Repo CI checks. Would enabling Security Approvals → “Allow changes to security markings in this repository” and disabling reapprovals allow me to edit my repo? Or, is their only option to gain access to all the markings in that repo?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-20T16:44:19.932Z updated=2024-05-20T16:44:19.932Z -->

The latter: a user is not able to write logic in a repository that handles marked data for markings they do not have access to.
