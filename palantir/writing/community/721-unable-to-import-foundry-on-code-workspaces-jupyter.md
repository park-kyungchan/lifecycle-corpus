---
title: "Unable to import 'foundry' on Code Workspaces (Jupyter)"
source_url: "https://community.palantir.com/t/721"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "578d1b3a95ae75d81b49b512c167082ff4b17843fa9dbe0434eeb9b49523e7d1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Unable to import 'foundry' on Code Workspaces (Jupyter)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-15T14:55:24.818Z updated=2024-07-15T14:55:24.818Z -->

In my Jupyter workspace, I’m running into 'ModuleNotFoundError: No module named ‘foundry’ on trying to use: `from foundry.transforms import Dataset`.

I didn’t change anything in the .yml file and I’ve already ‘added’ the dataset from the left pane. I created a new workspace and faced the same issue.

How could I fix this?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-06-16T19:42:49.844Z updated=2025-06-16T19:42:49.844Z -->

Hey, we expect this library to be pre-installed in Jupyter code workspaces. Are you still facing this issue?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-06-19T09:11:58.333Z updated=2025-06-19T09:11:58.333Z -->

This is almost from an year ago, so I’m not sure. I think I ended up deleting and creating a new workspace and the error went away.
