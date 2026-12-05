---
title: "Joining to the closest row"
source_url: "https://community.palantir.com/t/1031"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83f3e89e3b532b27d5750e099f3c15b4eabb7f735adb8428530ae051810c64d9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Joining to the closest row

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-14T19:58:58.437Z updated=2024-08-14T19:58:58.437Z -->

I’ve got outputs (output1 and output2) from two transforms (transform1 and transform2). For each “output1” I receive I need to find the most recent “output2” and then do some math. Each row has a timestamp. Is there any easy way to do this in Pipeline Builder? The data set is streaming for what it’s worth.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-08-16T02:32:11.096Z updated=2024-08-16T02:32:11.096Z -->

Hey @user

This would probably work:

1. Cross join to find all possible combinations of the 2 timestamps

2. Find the difference between the 2 timestamps in each row

3. Window: Partition by key and rank the difference to get the least difference for each key (rank 1) and filter the whole thing by rank = 1.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-19T15:00:30.861Z updated=2024-08-19T15:00:30.861Z -->

Building on the above, if I understand correctly, this sounds like something that you can do with a stateful Outer Caching Join. It sounds like your have two streams and want to join all the frames with the waypoint stream for part of the answer above.
