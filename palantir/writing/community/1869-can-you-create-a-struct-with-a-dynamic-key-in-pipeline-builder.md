---
title: "Can you create a struct with a dynamic key in pipeline builder?"
source_url: "https://community.palantir.com/t/1869"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "82ba01347a2fed53bdfa603b877b003b4d64b3d2c5f0c877ac8aa49499e8c388"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can you create a struct with a dynamic key in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-13T17:14:57.714Z updated=2024-11-13T17:14:57.714Z -->

Hi! I am trying to use pipeline builder to construct an API payload. The problem is this payload includes a struct with a {key: value} pair where the key is dynamic per row. I tried using format string but the problem is nesting it into the overall struct payload then wraps the struct in quotes which makes the API read it incorrectly. Is there any way to use a dynamic key in pipeline builder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-13T17:27:26.051Z updated=2024-11-13T17:27:26.051Z -->

Hey, would constructing a Map type work for your use case? Structs are meant to have predefined fields with concrete field names, while maps are meant to have dynamic keys.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-13T21:40:22.023Z updated=2024-11-13T21:40:22.023Z -->

Yes! looks like that works for me, I just had to add additional columns to store the map keys/values as single value arrays to get them to work with the create map operation.
