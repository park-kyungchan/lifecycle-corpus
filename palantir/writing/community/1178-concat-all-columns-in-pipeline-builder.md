---
title: "Concat all columns in Pipeline Builder"
source_url: "https://community.palantir.com/t/1178"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c8f38a8c2dc1f38cab5c4f1ccebb2bb78c371e75437421ad8d565f70c2f3c0a1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Concat all columns in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-29T23:19:51.545Z updated=2024-08-29T23:19:51.545Z -->

Is there an easier way to concat all columns? We have several tables with >50 columns where we need to concat all column and hash them to create a unique primary key. An easier way to “select all” would be great.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-29T23:23:37.893Z updated=2024-08-29T23:23:37.893Z -->

Found a way to do this!

Select all columns here (in screenshot) and create a struct. then cast to string

[![Screenshot 2024-08-29 at 4.49.56 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5ecf61b0133e320dc8072c2ba0adca90ef63e286_2_517x204.png)Screenshot 2024-08-29 at 4.49.56 PM1860×734 70.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5ecf61b0133e320dc8072c2ba0adca90ef63e286.png)

[![Screenshot 2024-08-29 at 4.52.50 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5b3be9f7a264d0f95252bcfe5b4599e2a3f3f79a_2_515x375.png)Screenshot 2024-08-29 at 4.52.50 PM1946×1416 246 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5b3be9f7a264d0f95252bcfe5b4599e2a3f3f79a.png)
