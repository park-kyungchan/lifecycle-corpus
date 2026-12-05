---
title: "Use LLM block returning null with reasoning models"
source_url: "https://community.palantir.com/t/3575"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c43d87daa9ea601eda8a06586b02c3522fd8ff4aa4fa4db8bd2e9fa7c450a19c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Use LLM block returning null with reasoning models

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-17T19:29:30.394Z updated=2025-04-17T19:29:30.394Z -->

I have a simple test prompt, as shown below. It works when using most models, but largely returns “null” on using reasoning-based models. o3-mini and o1-mini always returned null. Grok-3-Mini-Reasoning returned null for all but one.

[![Screenshot 2025-04-17 at 3.25.11 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7d554aa02929812406c74eee3a7c5b4797d2ff9f_2_517x336.png)Screenshot 2025-04-17 at 3.25.11 PM1935×1259 179 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7d554aa02929812406c74eee3a7c5b4797d2ff9f.png)

[![Screenshot 2025-04-17 at 3.25.51 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/feba0d720f748dd26652111cbb07b35dc46f44ea_2_690x433.png)Screenshot 2025-04-17 at 3.25.51 PM1996×1255 149 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/feba0d720f748dd26652111cbb07b35dc46f44ea.png)

Looking at the raw prompts, it doesn’t seem like there’s an output/try at all.

[![Screenshot 2025-04-17 at 3.28.25 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/66993c9ab1f9273a949dea4939a0c76288296b37_2_690x178.png)Screenshot 2025-04-17 at 3.28.25 PM716×185 9.12 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/66993c9ab1f9273a949dea4939a0c76288296b37.png)

Am I missing any config inputs? How do I debug this? Thanks.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-17T19:37:42.773Z updated=2025-04-17T19:37:42.773Z -->

Turned on errors and this is the error I’m getting:

```
{"ok":null,"error":"Encountered an unknown exception during completion"}

```

Grok-3-Mini-Reasoning does return non-null outputs for all test inputs now.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-17T20:36:44.486Z updated=2025-04-17T20:36:44.486Z -->

Hello! I did a little digging and this appears to be an error with our language model services. Working to resolve with other internal dev teams.

However, this is a good flag that we may need to show better error messages in this case.
