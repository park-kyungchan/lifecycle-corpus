---
title: "Using a Language Model in a library"
source_url: "https://community.palantir.com/t/470"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "45ce0d3c747784a903f9c61f3125493f8411201abb84f9ecb30ad980c536b0f7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Using a Language Model in a library

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T10:16:30.708Z updated=2024-06-20T10:16:30.708Z -->

Is it possible to create a library that uses a palantir-provided model (like GPT/Llama3)?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-21T10:18:45.172Z updated=2024-06-21T10:18:45.172Z -->

There shouldn’t be any blocker to do so. You might try and report here if that works ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-21T10:53:14.111Z updated=2024-06-21T10:53:14.111Z -->

Hey @user - you’re right, it is a Python function after all and can take any input with any type. As long as it can be resolved at runtime and is used in a manner that is supported by transforms, anything can be passed in.
