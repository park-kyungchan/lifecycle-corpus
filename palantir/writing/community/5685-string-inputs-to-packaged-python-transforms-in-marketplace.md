---
title: "String inputs to packaged python transforms in marketplace"
source_url: "https://community.palantir.com/t/5685"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ab80ad9d7e10b7b4fd3b583d26c33d33f97c0586b14b150381cf621d33e761c8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# String inputs to packaged python transforms in marketplace

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-12-15T16:42:47.989Z updated=2025-12-15T16:48:39.529Z -->

I have a transform in a python code repository that I would like to package in marketplace and deploy to test/prod environments. Some of my code has environment-specific logic (e.g. append the name of the environment to certain resources, don’t make API calls in test environment, etc), so when I deploy my marketplace product I would like to pass in the name of the environment as a parameter. What is the best way to accomplish this?
