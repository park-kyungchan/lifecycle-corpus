---
title: "One pipeline Builders, N Streaming datasets - How to replay only one?"
source_url: "https://community.palantir.com/t/4934"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1acd4162992a94e248525f0e3f834c3e741917543ede7fcd52c48744f00f05f4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# One pipeline Builders, N Streaming datasets - How to replay only one?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-09-01T15:58:22.438Z updated=2025-09-01T15:58:22.438Z -->

I have one pipeline builder, which produces N streaming datasets as outputs.

I want to replay only one (because on the graph, they are not dependent on each other).

How can I replay only one of the outputs ?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2b7b0cb0678ed5b017eb2cca390b9528f361052b_2_690x214.png)image1080×335 16.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2b7b0cb0678ed5b017eb2cca390b9528f361052b.png)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-09-02T13:11:12.438Z updated=2025-09-02T13:11:12.438Z -->

I don’t think this is possible currently today. A workaround would be to split this pipeline up into two separate pipeline builders and then you will be able to manage deployment of each dataset separately.
