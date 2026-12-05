---
title: "Are there any ways to tell how long roughly each node in a pipeline takes to build?"
source_url: "https://community.palantir.com/t/2858"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7c47351d7e5da5ebf6e97e6187a11467880253db7b0558697aabc59b3a2be477"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Are there any ways to tell how long roughly each node in a pipeline takes to build?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-11T16:40:06.734Z updated=2025-02-11T16:40:06.734Z -->

Outside of filtering or deleting nodes on a branch, is there a way to tell how long each node in a Pipeline Builder takes? E.g. if we know a build took 10 minutes, would be nice to understand how much of that was taken up by each node

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-11T16:58:51.419Z updated=2025-02-11T16:58:51.419Z -->

Hey, thanks for posting! Right now the best you can do involves some artistry in reading the spark and job details of the build.
