---
title: "Best way to convert Struct to Array<Struct>?"
source_url: "https://community.palantir.com/t/2277"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e62f12725bbb03f3823242e4c41efd20d36b158f4866b85f064b072babeb2a08"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Best way to convert Struct to Array<Struct>?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-19T22:31:30.802Z updated=2024-12-19T22:31:30.802Z -->

Hello!

Wondering what the best way to convert a Struct to an Array of Structs. The current workaround I am trying is making the struct a String then trying to regex replace the curly braces with curly braces inside of brackets.

Currently:

{“key1”:1, “key2”:2}

Desired:

[ {“key1”:1, “key2”:2} ]

Are there any built-in transforms I can use or chain together?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-19T22:36:53.433Z updated=2024-12-19T22:36:53.433Z -->

Hey! I believe what you’re looking for is the Create Array expression

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-19T22:56:35.412Z updated=2024-12-19T22:56:35.412Z -->

@user Is it expected that we can pass in a column to the Create Array expression?

[![Screenshot 2024-12-19 at 2.55.59 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/76dc0ca4297253a38aed4ccce9bb6c29986d361c_2_690x159.png)Screenshot 2024-12-19 at 2.55.59 PM1984×458 52.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/76dc0ca4297253a38aed4ccce9bb6c29986d361c.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-20T14:08:07.607Z updated=2024-12-20T14:08:07.607Z -->

Yes you should be able to select any column. Are there any errors upstream? If not can you test this out on a manually entered table too to see if you’re able to select the columns

[![Screenshot 2024-12-20 at 9.06.52 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c7c6e710a1f9837d737c65618b7d2390b801976b_2_690x326.png)Screenshot 2024-12-20 at 9.06.52 AM1056×499 31.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c7c6e710a1f9837d737c65618b7d2390b801976b.png)
