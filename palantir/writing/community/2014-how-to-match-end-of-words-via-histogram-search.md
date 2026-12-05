---
title: "How to match end of words via histogram search?"
source_url: "https://community.palantir.com/t/2014"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4b530ebaf522a91a5edb76ef124b4e024c53a87efd395d5f52f2bb65a63913c0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How to match end of words via histogram search?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-26T13:17:28.449Z updated=2024-11-26T13:17:46.194Z -->

I have values in a string property of an object that are shaped like:

- `abcdef`

- `0000123`

I want users to be able to find `0000123` when they search for `123` or find `abcdef` when they search for `def`.

Which widget/configuration should I use in workshop to achieve this ?

Filter widget with keyword selector ? something else ?
