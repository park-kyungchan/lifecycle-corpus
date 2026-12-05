---
title: "Pipeline transform - binary column to struct?"
source_url: "https://community.palantir.com/t/1894"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a8951198421380ff5115be75250631eeb66ffe5e799a00fcf09d63d0fed4c044"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline transform - binary column to struct?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-15T18:54:30.967Z updated=2024-11-15T18:54:30.967Z -->

If I have a binary column and add it to a struct, do those values get converted to base64 strings?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-15T19:12:44.090Z updated=2024-11-15T19:12:44.090Z -->

Not automatically, you’ll just get the binary string as the value in your struct
