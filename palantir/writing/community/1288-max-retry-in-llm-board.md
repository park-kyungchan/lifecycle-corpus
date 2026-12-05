---
title: "Max Retry in LLM Board"
source_url: "https://community.palantir.com/t/1288"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c70c394e92391cea5691d5b1ff574825703de5bd55dcbe3b40a23e8347beae68"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Max Retry in LLM Board

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-16T17:16:52.569Z updated=2024-09-16T17:17:09.922Z -->

How many retries are done (to ensure structure) in the backend during use LLM board in builder?

And is that configurable ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-16T17:37:26.960Z updated=2024-09-16T17:37:26.960Z -->

Today we retry the output type coercion three times. This isn’t configurable today.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-17T12:11:54.790Z updated=2024-09-17T12:11:54.790Z -->

Hey @user , follow up: are we batching requests in the backend? Asking since batching API calls is cheaper and cost is becoming a concern at scale.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-09-17T13:33:51.600Z updated=2024-09-17T13:33:51.600Z -->

We’re not batching calls today, but we do parallelize individual LLM calls.
