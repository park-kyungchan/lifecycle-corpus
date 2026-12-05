---
title: "How to see how many LLM tokens were used in a dataset build in Pipeline Builder?"
source_url: "https://community.palantir.com/t/1774"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a8aba7deb1569874a23065120ac148d8da1a61c6dde772eef2355d1c2c50f188"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to see how many LLM tokens were used in a dataset build in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-06T16:47:57.439Z updated=2024-11-06T16:47:57.439Z -->

Hey Pipeline Builder team, is there a way to see how many tokens were used by a dataset build that involved using UseLLM nodes?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-06T16:53:58.148Z updated=2024-11-06T16:53:58.148Z -->

Hi! We’re currently working on getting build metrics (which will include token count estimates) but for now you can see the estimates on previews and estimate how many tokens the entire build would take using that as a proxy

[![Screenshot 2024-11-06 at 11.53.50 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6e43dc00989303700179fe9de8284392a933ee49_2_690x208.png)Screenshot 2024-11-06 at 11.53.50 AM1790×540 54.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6e43dc00989303700179fe9de8284392a933ee49.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-06T16:54:55.129Z updated=2024-11-06T16:54:55.129Z -->

You can also use the trial runs if you want to go more granular or pick a specific row that you know is more computationally heavy and get an estimate from that

[![Screenshot 2024-11-06 at 11.54.48 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b23e39e5511841616c2153dcb3949347ab9505d0_2_690x236.png)Screenshot 2024-11-06 at 11.54.48 AM2074×710 61.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b23e39e5511841616c2153dcb3949347ab9505d0.png)
