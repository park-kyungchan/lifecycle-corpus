---
title: "Can I see the full prompt in Use LLM?"
source_url: "https://community.palantir.com/t/809"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3905df9a19a81e6ba8ec1fd83bee71ee1bf350bacee8501aeb97e8fc7153b7e7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can I see the full prompt in Use LLM?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-23T11:49:43.581Z updated=2024-07-23T11:49:43.581Z -->

I’d like to know what extra context gets added to my prompt, especially when configuring the output to be a struct. (This will help me comfortably refer to the various properties of my output in my prompt.)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-23T14:14:56.442Z updated=2024-07-23T14:14:56.442Z -->

Hey this currently isn’t supported to be shown in the UI right now, but we’ve heard this feedback a few times so can talk with our team and look into scoping it!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-06T16:47:12.321Z updated=2025-01-06T16:47:12.321Z -->

This is now supported in Pipeline Builder! Go to the trial run and select the </> icon and it should take you to this pop up:

[![Screenshot 2025-01-06 at 11.46.13 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6b23dc58f081bd3b07d0dbe616e5fed05d3e52fb_2_690x397.jpeg)Screenshot 2025-01-06 at 11.46.13 AM1600×922 219 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6b23dc58f081bd3b07d0dbe616e5fed05d3e52fb.jpeg)e

Full documentation can be found under trial runs: https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm#trial-runs
