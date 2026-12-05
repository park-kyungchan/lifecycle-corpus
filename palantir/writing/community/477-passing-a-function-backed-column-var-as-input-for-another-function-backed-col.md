---
title: "Passing a function backed column var as input for another function backed col"
source_url: "https://community.palantir.com/t/477"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "86f6bcdb449608a4b2f588eee630126abb0c98b43279a9e7fcd15b74c74a481f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Passing a function backed column var as input for another function backed col

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T16:31:57.076Z updated=2024-06-20T16:35:29.756Z -->

As of ~beg 2023, it wasn’t possible to pass a function-backed col variable into another function-backed col, but just wanted to confirm that’s still the case! I have a workshop with a fn backed col and I need to pass it as input for another fn-backed col in the same table. I could just run the first function again in my second fn but would save time if i could save the result of the first fn (i could refactor my function to be a multi-col backed function as well, it would just make the fn pretty large)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-25T14:11:05.398Z updated=2024-06-25T14:11:05.398Z -->

Hey @user, currently this is not possible. As you mentioned, the recommended approach would be to refactor to a multi-column function.
