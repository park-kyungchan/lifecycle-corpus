---
title: "How to check the versions of libraries used in a transform job?"
source_url: "https://community.palantir.com/t/4261"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "39d2b8ee761adc3794c3ae6f75abeef29e57239f8955f04748f0c74d6a79ec8a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to check the versions of libraries used in a transform job?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-19T23:57:29.991Z updated=2025-06-19T23:57:29.991Z -->

My transform job failed, and I suspect it is related to a bad library version used in the job. How do I verify which library version was used in the job?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-19T23:58:31.180Z updated=2025-06-19T23:58:31.180Z -->

Open the job tracker page, and click “Spark details” → “Dependencies”

[![Screenshot 2025-06-19 at 7.56.03 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/82e5faad863b8a73ae7921f63be3f6e5433bc743_2_690x105.png)Screenshot 2025-06-19 at 7.56.03 PM1216×186 16 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/82e5faad863b8a73ae7921f63be3f6e5433bc743.png)

[![Screenshot 2025-06-19 at 7.57.09 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/890507b949c06d7cefb835d90decd3106eb5ff40_2_690x293.png)Screenshot 2025-06-19 at 7.57.09 PM1143×486 41.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/890507b949c06d7cefb835d90decd3106eb5ff40.png)
