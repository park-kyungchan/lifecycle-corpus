---
title: "In Pipeline Builder, how do I cast a string epoch milliseconds column to a timestamp?"
source_url: "https://community.palantir.com/t/594"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2efe31a23950cbb68a63439b8d34887c9df81ed7201f2e9542e4541eaeb11c7c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# In Pipeline Builder, how do I cast a string epoch milliseconds column to a timestamp?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-01T21:54:24.220Z updated=2024-07-01T21:54:24.220Z -->

I don’t see a format string option for epoch seconds or epoch millis.

[![Screenshot 2024-07-01 at 5.53.38 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/a1b0f115c8e6410ce32e63a213cd8fb9b4b6e59c_2_690x382.png)Screenshot 2024-07-01 at 5.53.38 PM2014×1116 239 KB](https://canada1.discourse-cdn.com/palantir/original/1X/a1b0f115c8e6410ce32e63a213cd8fb9b4b6e59c.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-01T21:55:44.656Z updated=2024-07-01T21:55:44.656Z -->

I needed to cast to a long first, then the right options came up (thanks Drew!).

[![Screenshot 2024-07-01 at 5.55.14 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/480ee037af214e8f266d2301794059b554649825_2_690x282.png)Screenshot 2024-07-01 at 5.55.14 PM2004×820 56.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/480ee037af214e8f266d2301794059b554649825.png)
