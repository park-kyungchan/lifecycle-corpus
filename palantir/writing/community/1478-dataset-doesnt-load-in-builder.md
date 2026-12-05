---
title: "Dataset doesn't load in Builder"
source_url: "https://community.palantir.com/t/1478"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cabc5fd13d66b82f9a11f87289617d5f7bbb3dbd5f45240b5685ca13b4e455a7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dataset doesn't load in Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-08T12:44:01.966Z updated=2024-10-08T12:44:01.966Z -->

I have a 21MB (1.4m rows, 15 cols) dataset that I’m trying to load into a batch Builder pipeline. This doesn’t load and shows 'Building…". I see this with other datasets as well.

[![Screenshot 2024-10-08 at 1.43.48 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3c450e2d1cc2528c81a33b8016b077de42bca648_2_525x500.png)Screenshot 2024-10-08 at 1.43.48 PM544×518 9.27 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3c450e2d1cc2528c81a33b8016b077de42bca648.png)

How can I resolve this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-08T13:07:59.485Z updated=2024-10-08T13:07:59.485Z -->

The immediate remediation here was to cancel the current on going build for Item which allowed it to load in the new builder file.
