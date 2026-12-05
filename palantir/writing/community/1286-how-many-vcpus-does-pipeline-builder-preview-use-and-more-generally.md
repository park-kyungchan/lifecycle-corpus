---
title: "How many vCPUs does Pipeline Builder preview use? And more generally"
source_url: "https://community.palantir.com/t/1286"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cea50688d8f4de04991b6b4c6156b2d24db5fedd838f4461bca70bb75132cb7c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How many vCPUs does Pipeline Builder preview use? And more generally

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-16T09:46:34.226Z updated=2024-09-16T09:46:34.226Z -->

We are looking to optimize the split of our vCPUs between Default Queue and User Home Folder Resource Queues and are wanting to understand how many to keep in the User Home Folder Queue.

To my understanding Pipeline Builder Preview uses the Extra Large Profile?

![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/f747fca9056c0a4061d1bbd649d856c5eedaf9d6.png)

Does that mean that the preview’s use 257 vCPUs…? (driver + executor cores * num executors) Or does it generally use a smaller amount and somehow scale up to 128 max…?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-16T12:03:45.637Z updated=2024-09-16T12:03:45.637Z -->

Hey Max, not sure I fully understand the question, the preview spark module is shared between all users.

We also configure it to use dynamic allocation so the number of executors will dynamically scale up and down over time.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-16T15:47:27.287Z updated=2024-09-16T15:47:27.287Z -->

Hey [user], I was trying to understand on average how many vCPUs to provision to user home folder resource queue (where to my understanding the two main sources of Compute here are PB Preview and Contour)…

Therefore was looking in to trying to estimate if we have x concurrent builders running pipelines, how many vCPUs is that likely to use?

To do so my thought process was 1. what profile does PB Preview use (I think extra large?) 2. how many vCPUs does that actually equate to (seems this in itself is also dynamic based on previous previews ran in this pipeline?)
