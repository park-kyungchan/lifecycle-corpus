---
title: "AIP Logic function erroneously outputting object set rid"
source_url: "https://community.palantir.com/t/335"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "aa198f58cdc66794ae3cf8ec0f43fd8531b5653b00ae15c8871f4a8685f3a884"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# AIP Logic function erroneously outputting object set rid

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-04T14:40:38.631Z updated=2024-06-04T14:40:38.631Z -->

My logic function will sometimes output the rid of the object set I’ve given it as a data input. It works every other time. In the prompt I explicitly tell it not to output an rid and give it a couple examples of what it should output. Yet it still sometimes gives an rid output. Any hints?

Screenshots attached are of demo data and publicly available data. One shows when it works, and one when it outputs rid.

Thanks–

[![Screenshot 2024-06-04 at 13.43.59](https://canada1.discourse-cdn.com/palantir/optimized/1X/6699f587037e1340160b8a5c8c9d0d350a047bdf_2_690x497.png)Screenshot 2024-06-04 at 13.43.592104×1516 341 KB](https://canada1.discourse-cdn.com/palantir/original/1X/6699f587037e1340160b8a5c8c9d0d350a047bdf.png)

[![Screenshot 2024-06-04 at 13.43.59](https://canada1.discourse-cdn.com/palantir/optimized/1X/6699f587037e1340160b8a5c8c9d0d350a047bdf_2_690x497.png)Screenshot 2024-06-04 at 13.43.592104×1516 341 KB](https://canada1.discourse-cdn.com/palantir/original/1X/6699f587037e1340160b8a5c8c9d0d350a047bdf.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-04T15:44:37.731Z updated=2024-06-04T15:44:37.731Z -->

Oh thanks Taylor, here is an example of the desired output.

[![Screenshot 2024-06-04 at 13.42.34](https://canada1.discourse-cdn.com/palantir/optimized/1X/8fe198fbee3287a3aae2cfe2afc55865a5ffbe4d_2_690x364.jpeg)Screenshot 2024-06-04 at 13.42.341920×1015 164 KB](https://canada1.discourse-cdn.com/palantir/original/1X/8fe198fbee3287a3aae2cfe2afc55865a5ffbe4d.jpeg)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-05T08:16:56.727Z updated=2024-06-05T10:20:33.822Z -->

Thanks, your first bullet is correct and it is what I have.

I’m always interested in the same object set (the full ~90 list).

I will try breaking it into several blocks though, thanks for the idea.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-06-05T08:51:06.630Z updated=2024-06-05T08:51:06.630Z -->

Hi Taylor, I managed to make it more robust and here’s how:

1. As you suggested, I broke the prompt down into several blocks.

2. I removed the object set as the ATA chapters (an aviation industry standard) is actually known by GPT, so I didn’t need to provide it as data input.

Thanks for your input

Stef–
