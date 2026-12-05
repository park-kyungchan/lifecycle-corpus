---
title: "[FR] Edit pipeline builder transform blocks with LLMs"
source_url: "https://community.palantir.com/t/1970"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c77da1d2ddef9539fc8e99988399f42988a66a11d6abeb9a87f92bc022af8bec"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# [FR] Edit pipeline builder transform blocks with LLMs

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-22T09:06:55.407Z updated=2024-11-22T09:06:55.407Z -->

The generate tool is extremely useful to build fast and more reliably some transform blocks that have repetitive logic.

One potential improvement of the platform would be to not only generate from scratch, but feed one or several block themselves as input to the LLM for it to change the code (potentially on a branch to benefit from a “diff” like workflow to detect hallucinations)?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-22T15:44:13.097Z updated=2024-11-22T15:44:13.097Z -->

Is the use case here simply to almost copy a set of logic but where each copy has some minor differences that only an llm could fit?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-11-22T15:57:33.273Z updated=2024-11-22T15:57:33.273Z -->

Not copy, but edit: let’s say I have a an if/else statement:

if value <10 then “a”

elif value <100 then “b”

elif value <1000 then “c”

…

In pipeline builder it would take me quite a few clicks if I wanted to update 10, 100, etc. to 20, 200, etc.

This would probably be an easy job for an LLM to take adapt the json serialization from a prompt “Double all the values of the if/else statements in this transform block” and save a bunch of time (especially for users that wouldn’t copy the serialized json, edit in a IDE then paste back the new transform and adjust the links manually to use the new version).
