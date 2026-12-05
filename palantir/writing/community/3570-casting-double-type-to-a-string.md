---
title: "Casting double type to a string"
source_url: "https://community.palantir.com/t/3570"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7d2b02a8153493ee33af762e68f6361f3a70ada7e083ad8f4d1f62028de9dcca"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Casting double type to a string

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-17T13:46:06.484Z updated=2025-04-17T13:46:06.484Z -->

I am trying to cast a double type to a string, and it’s converting it to scientific notation. I am then trying to use format string, but I’m getting a `The format string you've entered is invalid. Please ensure you're using the correct placeholders` error using the `%f` argument. Is there something I’m doing incorrectly?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4229a1f6d9b97fbd52c68cefd8641d9384dcbeaa_2_690x230.png)image962×322 18.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4229a1f6d9b97fbd52c68cefd8641d9384dcbeaa.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-17T13:47:04.600Z updated=2025-04-17T13:47:04.600Z -->

Hey @user I think you want to use format string on the double column first, something like this:

[![Screenshot 2025-04-17 at 9.45.02 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/57bf253b9055ed78d9b3a10970a206a40b6592b9_2_690x372.png)Screenshot 2025-04-17 at 9.45.02 AM694×375 19 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/57bf253b9055ed78d9b3a10970a206a40b6592b9.png)
