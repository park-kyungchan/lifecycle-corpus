---
title: "Is filter is in with a string the same as filter OR ="
source_url: "https://community.palantir.com/t/1744"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c141b732ebace964cd4688c8d0c75739799f11329b9ccc9a3794ba5545bf9f64"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is filter is in with a string the same as filter OR =

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-04T14:43:35.299Z updated=2024-11-04T14:43:35.299Z -->

AIP Generate made the following expression and I want to make sure the two are equivalent and that my pipeline isn’t doing a string contains characters on the string rather than string equality, as the docs for the Is in board suggest it only accepts arrays not single strings (and in python for example is in on an array would do string equality, but is in on a string would check if it was contained).

Simple question is if the two of these are equivalent or not?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/67745539b4b6000b4df0469b21cd111d0c3da65b_2_690x482.png)image909×636 34.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/67745539b4b6000b4df0469b21cd111d0c3da65b.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-04T15:13:11.801Z updated=2024-11-04T15:13:11.801Z -->

`IsIn` will return true if at least one element of the array *equals* the value.
