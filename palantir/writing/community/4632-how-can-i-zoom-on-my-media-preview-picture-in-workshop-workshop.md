---
title: "How can I zoom on my Media Preview (picture) in Workshop ?workshop"
source_url: "https://community.palantir.com/t/4632"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6d816b64b1807613c89677b12c70d0632de64cd885f71951a28ee8d986464f22"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I zoom on my Media Preview (picture) in Workshop ?workshop

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-30T10:39:32.970Z updated=2025-07-30T10:39:32.970Z -->

I am displaying a media item in the Media Preview widget in Workshop. It is a picture which is fairly dense. I want to let my users to zoom in, pan, rotate …

How can I let me users zoom on pictures displayed in media-preview widget ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-30T10:40:12.319Z updated=2025-07-30T10:40:33.588Z -->

You can use the Image Annotation widget instead. Filling in the config with undefined/empty object set is enough and given it has the zooming/panning/rotation, it will fit the need.

See picture: top is the media preview, bottom is the image annotation.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3e4560cf773f659e86682f983589af8deece30d9_2_690x473.jpeg)image1400×961 114 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3e4560cf773f659e86682f983589af8deece30d9.jpeg)
