---
title: "Mark a PR as draft / do not merge in Code Repos"
source_url: "https://community.palantir.com/t/2527"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "51f86f73128e3ef2b32dae9916cdd4d295d4c3d848fefebbfcd54009002f5912"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Mark a PR as draft / do not merge in Code Repos

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-13T18:14:17.460Z updated=2025-01-13T18:14:17.460Z -->

When working with code, you often want eyes on a PR before it’s totally ready to merge. Usually this is done by marking the PR as a draft, or by giving it a “Do Not Merge” label. It would be great if Code Repositories supported this.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-13T18:50:38.187Z updated=2025-01-13T18:50:38.187Z -->

This isn’t explicitly supported as it’s own feature in Code repos but you can set the master/main branch to be protected with ‘require no rejections’, and then self-reject the PR immediately after creation to prevent merging.
