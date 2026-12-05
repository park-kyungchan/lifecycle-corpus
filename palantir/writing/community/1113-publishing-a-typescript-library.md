---
title: "Publishing a Typescript library"
source_url: "https://community.palantir.com/t/1113"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ca3051340e9c031acf08f177201400d8f5c61e28ed51dcb4e3a1297d46d5a168"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Publishing a Typescript library

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-22T08:51:45.709Z updated=2024-08-22T08:51:45.709Z -->

In order to share common Typescript code between repositories, I want to create a TS library. However, creating a new code repository and clicking the “Library” tab, it only shows Python libraries, not TS.

Is there a way to publish a TS library through code repositories or any other recommended way of sharing TS code between repos?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-30T00:48:07.991Z updated=2024-08-30T00:48:07.991Z -->

To share TypeScript code between repositories, you could use query-functions if the functions have no side effects

https://www.palantir.com/docs/foundry/functions/query-functions/
