---
title: "Pipeline builder \"join array\" - multiple new lines"
source_url: "https://community.palantir.com/t/740"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3d5ec509d1c0f90c152e68580393892a7735c58cbf3b00319c9bca069390ab0d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Pipeline builder "join array" - multiple new lines

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-16T16:02:27.302Z updated=2024-07-16T16:02:27.302Z -->

In pipeline builder, is there a way to join an array with multiple new lines as the separator? If I try and use ‘\n \n’ as the separator, or any variation thereof, I just get the literal \n being used instead of new lines

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-16T16:44:18.085Z updated=2024-07-16T16:44:18.085Z -->

Can you throw the two new lines in a constant column and then join the array on that?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-16T16:55:49.232Z updated=2024-07-16T16:55:49.232Z -->

[![Screenshot 2024-07-16 at 12.55.33 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/9480b0f237f743b2a3f57f38cc9f81bf6549b540_2_690x399.png)Screenshot 2024-07-16 at 12.55.33 PM2068×1198 192 KB](https://canada1.discourse-cdn.com/palantir/original/1X/9480b0f237f743b2a3f57f38cc9f81bf6549b540.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-16T18:43:32.399Z updated=2024-07-16T18:43:32.399Z -->

That works, thank you!
