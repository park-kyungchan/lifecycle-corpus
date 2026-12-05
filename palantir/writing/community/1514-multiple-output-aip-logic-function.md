---
title: "Multiple Output AIP Logic Function"
source_url: "https://community.palantir.com/t/1514"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b6758bd7683b74f8796ab4a017e5b44650c3274369b75e1ee9ccc79f3dfc8860"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Multiple Output AIP Logic Function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-10T22:36:46.635Z updated=2024-10-10T22:36:46.635Z -->

I have an AIP logic function that takes 3 input parameters (strings) that filter an object set, perform an LLM task and outputs a struct. I want to collect the output for every unique combination of the 3 input parameters into an object so if a user requests the same input parameters I can re-use a previous struct response and don’t have call the LLM again.

How can I output a struct from the function and also collect a new object? It seems like AIP Logic only allows for one output.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-03-20T17:49:50.206Z updated=2025-03-20T17:49:50.206Z -->

Hey Aram (well more for anyone else who finds this thread), you can return multiple values by using the “Create struct” block and using that as the output of your logic function.

Create struct does (currently) have the limitation that the values must be ‘literals’, they can’t be objects or object sets (although they *can* be the primary key of an object, so not as limiting as it might seem at first)
