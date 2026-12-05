---
title: "How do I change the profiles in a Jupyter Code Workspace?"
source_url: "https://community.palantir.com/t/4497"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1f4f4c41cabeb5a38f6e14115571cc75ef2fa4c8976b75c98ffbf3b2d956427f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I change the profiles in a Jupyter Code Workspace?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-15T10:36:49.787Z updated=2025-07-15T10:36:49.787Z -->

I have a transform published via code-workspace, with jupyer codenotebook as an editor.

I want to bump the memory and vCPUS allocated to my build. How do I perform this change ?

In a standard code repository, in spark, I would change the spark profile.

I see an option to change the resources attributed to the workspace itself (so when I’m dev-ing) but that’s unclear if it affects the builds ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-15T18:04:00.562Z updated=2025-07-15T18:04:00.562Z -->

The compute profile in workspace setting manages the resource profile for the code workspace container.

If you want to update the resource profile of the published container transform in code workspace, click on the output dataset in code workspace and edit dataset transform. From there, you can choose the compute profile for the container transform.
