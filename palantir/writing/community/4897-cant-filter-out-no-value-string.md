---
title: "Can't filter out \"No value\" string"
source_url: "https://community.palantir.com/t/4897"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d5d7f4f37e15a1df59ff19176c32c37f7ec37e12bba51164811eebd297298cef"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can't filter out "No value" string

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-28T22:01:26.302Z updated=2025-08-29T06:53:06.977Z -->

I’m building a workshop and I’ve run into a strange issue where I’m taking an object set and trying to filter out the objects that have a certain string property set to null. the filter seems to filter out the first “No value” attached in the first image, but there’s this other black text version of “No value” that passes through the filter (and no it’s not the literal text “No value” because when I try printing it out its just blank). the weirdest part is that i’ve tried using this (second attachment) filter which it still passes through. Is there any way to filter out that second “No value”?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/195283eb9b389c3c9aa1777f6a3af6bfd2c49245_2_690x63.png)image1352×124 8.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/195283eb9b389c3c9aa1777f6a3af6bfd2c49245.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/35ea51ae8c4a1eef548d3e4e7680e687e3f6252e_2_382x500.png)image728×952 42.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/35ea51ae8c4a1eef548d3e4e7680e687e3f6252e.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-28T22:20:05.637Z updated=2025-08-28T22:20:05.637Z -->

You likely need to filter out the empty string in addition to null values. Unfortunately, Workshop doesn’t have a great way to use the empty string in a filter variable. As a workaround, if you filter the object set rather than creating a filter variable, you can select the empty string in the dropdown. Just click the highlighted tiny blue section in the dropdown:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/ade808dfbb50107e9c5a8fdc987f074d1e322a90_2_517x165.png)image1376×442 59.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/ade808dfbb50107e9c5a8fdc987f074d1e322a90.png)

It’s smaller than the rest of the suggestions because it has no text in it, but it should be there (and will likely be the first alphabetically). Once you select that, you should be able to filter it out.
