---
title: "How can I avoid users loosing access when new markings are added upstream my pipeline?"
source_url: "https://community.palantir.com/t/918"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d9bbcafd3c1fa170f98b3bc736ecd5ee6bdedaed2d2be1d937fde8373e842801"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I avoid users loosing access when new markings are added upstream my pipeline?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-02T17:17:03.458Z updated=2024-08-02T17:17:03.458Z -->

I’m consuming data from an upstream pipeline. In my project, I unmark specific markings and then make a cut of the data available to my users.

Sometimes, new Markings are added upstream, and so my users loose access to their cut of the data, as they are not marked for unmarking.

How can I prevent this from happening ? How can I restrict or alert me when a new marking is propagated from upstream to my project ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-08-02T17:18:47.932Z updated=2024-08-02T17:26:57.175Z -->

You can use [Project Constraints](https://www.palantir.com/docs/foundry/security/project-constraints/).

In short: Project constraints allows you to define which markings are allowed or disallowed in your project folder.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/91f7648376cd7aefec86fbe4ee411b119e713fa0_2_322x500.png)image419×650 28.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/91f7648376cd7aefec86fbe4ee411b119e713fa0.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/ce84ee1e58b1fd547d0738f7bf6cd3f44dbef06a_2_257x500.png)image314×609 26.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/ce84ee1e58b1fd547d0738f7bf6cd3f44dbef06a.png)

At build time, the dataset will fail if a new marking not in the allowed or disallowed list is propagated.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fded79df0fe24c7b7e98dd7e38b9adb442399f13_2_690x203.png)image975×287 26.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fded79df0fe24c7b7e98dd7e38b9adb442399f13.png)

Setting up a build health-check on the dataset downstream should then alert one in case a marking is propagated.
