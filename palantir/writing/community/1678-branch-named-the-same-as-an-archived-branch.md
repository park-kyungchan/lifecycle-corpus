---
title: "Branch named the same as an archived branch"
source_url: "https://community.palantir.com/t/1678"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b3258b06a8c0b43ad6ce1d215e997afbc5ae44f80e7915cbc14cb938ac612f34"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Branch named the same as an archived branch

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-29T14:02:47.883Z updated=2024-10-29T14:02:47.883Z -->

I have a branch named A, it was deleted, and a new branch also named A was created. It seems like the underlying actual branch name is A1. So I can’t seem to properly use A as input to another pipeline on branch A. Current work around is to use A1 as a fallback, but is there a better way to handle this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-29T14:30:46.803Z updated=2024-10-29T14:30:46.803Z -->

Pipeline outputs are written to the Foundry branch associated with the pipeline branch, hence why yours are writing out to A1 on your new branch. If you need to write to Foundry branch A, you should unarchive and use the old branch.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-29T14:54:52.232Z updated=2024-10-29T14:54:52.232Z -->

This caused a lot of confusion. Because the new branch appears as A, even though the actual underlying name is A1. Can this be more clear in the frontend?
