---
title: "Layout Aware extraction for media in Pipeline builder - How to enable?"
source_url: "https://community.palantir.com/t/4064"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5b9e5cec6f1b3102b9d89487a88eded861603a843d0737e29d88a67e61c013b3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Layout Aware extraction for media in Pipeline builder - How to enable?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-02T08:16:57.396Z updated=2025-06-02T08:17:07.798Z -->

I want to extract the layout of documents in pipeline builder. I don’t see the “Layout aware” option. How can I enable this option ?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f4c61ff645c8818a0cd02dc926520e3d0c2b8e36_2_633x500.png)image655×517 41.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f4c61ff645c8818a0cd02dc926520e3d0c2b8e36.png)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-06-02T08:17:55.344Z updated=2025-06-02T08:22:37.951Z -->

You need to enable Open Source models in Control Panel, for this option to show up. You can validate the right models are available by checking `Model Catalog` application and look for “document information extraction”.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/d/d2ab579da98622566850c8726dfa6b6c0c4818aa.png)image459×261 11.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d2ab579da98622566850c8726dfa6b6c0c4818aa.png)

Also, as a bonus: you can preview the output of the model directly in Pipeline Builder !

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8cb3b7bb23329de3143598448a884b67ca8f1007_2_690x152.png)image2020×446 44 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8cb3b7bb23329de3143598448a884b67ca8f1007.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/882eeb42f65505838e3cd5a344714d46e1e317e0_2_690x443.jpeg)image1920×1235 317 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/882eeb42f65505838e3cd5a344714d46e1e317e0.jpeg)
