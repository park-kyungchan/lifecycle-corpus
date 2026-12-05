---
title: "Shared resource model in code workspaces"
source_url: "https://community.palantir.com/t/469"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dd5f2d9ba857246fc39f73d028addba8eb619d26fcbe84760275ca4da391bf35"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Shared resource model in code workspaces

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T09:55:54.513Z updated=2024-06-20T09:55:54.513Z -->

When multiple users are using a singular Jupyter workspace with multiple notebooks/branches am I right in assuming all these users/resources share the fixed resources of the profile.

For example if the memory profile was 8gb would all active processes in various files, from all users, have to stay under 8gb?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-20T13:03:07.241Z updated=2024-06-20T13:03:07.241Z -->

Hey [user] - thanks for the question and welcome to the Palantir Developer Community!

When working in a Jupyter workspace, resources aren’t shared across multiple users - each user gets their own session and own memory, which is allocated with the memory profile selected in their workspace settings. In fact, each users session is completely isolated from other users, so that you have your own view of your workspace that other’s can’t see.

When you set 8gb of memory in your own individualized workspace, it means your entire Jupyter instance (e.g. all processes running across notebook files, terminal processes, etc) has access to the pool of 8gb. You can think of it as having your own computer which is allocated 8gb of memory, where all your processes pull from the same resource pool.

Hope this helps answer your question
