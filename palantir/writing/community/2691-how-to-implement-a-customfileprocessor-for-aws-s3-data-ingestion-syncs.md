---
title: "How to implement a customFileProcessor for AWS S3 Data Ingestion Syncs?"
source_url: "https://community.palantir.com/t/2691"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "73c17af6592ab5e34df1fb60a9f1ceee68a90241d7a1bb291de722c6b92ea928"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# How to implement a customFileProcessor for AWS S3 Data Ingestion Syncs?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-29T16:19:47.690Z updated=2025-01-29T16:19:47.690Z -->

When creating data ingestion syncs for an AWS S3 Source Type, I have the option to implement a filter of type “customFileProcessor” (see screenshot below). However, there is no guidance on what types of filters I can actually implement. Is there an example of a yaml configuration that I could use to filter based on filenames, file contents, timestamp of modification etc. or any other supported conditions?

[![image (3)](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b13908d61d8637b2400e36301c25afcb98c8f739_2_539x499.png)image (3)766×710 28.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b13908d61d8637b2400e36301c25afcb98c8f739.png)
