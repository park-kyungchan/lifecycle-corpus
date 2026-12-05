---
title: "String interpolation in Foundry code workspaces"
source_url: "https://community.palantir.com/t/4259"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1890043ef8ba6f53c1040c4483f2d51d81a961f50ffcdea317cd82ae8acd6578"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# String interpolation in Foundry code workspaces

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-19T18:47:43.793Z updated=2025-06-19T18:48:25.476Z -->

Trying to do regex matching with a variable (so target string looks like “{my_variable}.”) for all rows in a dataset and Foundry doesn’t seem to like it. I’ve tried f strings, str.format, string templates and nothing works. Every time when I run my full Python transform I get 0 rows selected. Anyone know how to fix this?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-06-19T19:27:34.277Z updated=2025-06-19T19:27:34.277Z -->

Yeah like that, but inserting a variable into the string being used for regex matching
