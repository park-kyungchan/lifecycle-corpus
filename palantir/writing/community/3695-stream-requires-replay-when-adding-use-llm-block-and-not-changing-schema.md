---
title: "Stream requires replay when adding use LLM block and not changing schema"
source_url: "https://community.palantir.com/t/3695"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a810f1f2f7d0729a313edb2adf825481b89456d782404322a5505fd7f7a118cf"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Stream requires replay when adding use LLM block and not changing schema

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-28T11:43:49.603Z updated=2025-04-28T11:43:49.603Z -->

When adding a use LLM block to my existing stream, it requires a replay. I cannot replay because it outputs a backing dataset with a lot of processed data that I do not want to reprocess. My schema did not changed. How can I avoid this replay and deploy the changes only on new data?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-28T19:09:49.790Z updated=2025-04-28T19:09:49.790Z -->

Hey I don’t think this is supported today but tagging in @user who can chime in from the streaming team
