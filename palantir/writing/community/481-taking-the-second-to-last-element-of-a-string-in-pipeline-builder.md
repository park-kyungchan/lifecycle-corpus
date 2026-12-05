---
title: "Taking the second-to-last-element of a string in pipeline builder"
source_url: "https://community.palantir.com/t/481"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "44b281c05f0e6870791d8eac34100984e0090e936471494f8948631fe1f8e3ee"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Taking the second-to-last-element of a string in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T22:13:53.503Z updated=2024-06-20T22:13:53.503Z -->

Hello! Is it possible to get the second-to-last element of a string in pipeline builder (or any element in a string, for that matter)? Thank you!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-20T22:33:22.589Z updated=2024-06-20T22:33:22.589Z -->

Hey when you say element are you referring to a word or letter?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-20T22:35:05.751Z updated=2024-06-20T22:39:04.216Z -->

You can use regex extract for either of the above the regex will just change depending on what you’re trying to extract or split on an empty string and then take array element -2

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-20T22:49:40.481Z updated=2024-06-20T22:49:40.481Z -->

Or the “Right of string” and “Left of string” expressions take the right-most 2 characters, and then the leftmost 1 character

[![Screenshot 2024-06-20 at 3.48.24 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/5320908b47b96016c4d529b8d40e1e0aeb5a5d1e_2_626x500.png)Screenshot 2024-06-20 at 3.48.24 PM985×786 56.7 KB](https://canada1.discourse-cdn.com/palantir/original/1X/5320908b47b96016c4d529b8d40e1e0aeb5a5d1e.png)
