---
title: "Making iteration speed faster"
source_url: "https://community.palantir.com/t/6565"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-05-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c480c1c2f0e08bc1f8af43124b6a12aca4c5312e3bb7aaacee02905eeb5608aa"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Making iteration speed faster

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-05-08T20:50:48.834Z updated=2026-05-08T20:50:48.834Z -->

Hi, curious if anyone had experience with making iteration speed faster if you’re marketplacing changes from Dev space to Prod space.

Suppose you want to add 1 line of code to your function backed action to Prod. You’d have to

- 

add that line of code in dev

- 

commit + CI check + tag release

- 

upgrade action version

- 

upgrade marketplace package version in devops

- 

install new marketplace package version

I feel like there’s an incredibly high number of steps you have to go through to make a very small change.

Anyone have experience with accelerating this?
