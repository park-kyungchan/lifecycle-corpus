---
title: "Images from the internet embedded in Workshop or React app"
source_url: "https://community.palantir.com/t/5312"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ca0a90f5605debebc3a1e53c6b386604423fc00f840052839af2262a35328b92"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Images from the internet embedded in Workshop or React app

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-10-23T07:09:34.149Z updated=2025-10-23T07:09:34.149Z -->

I have a use-case which requires to embed pictures from the internet. The sites having those pictures are not known in advance (think about it like a google images search).

How to embed those images in a Workshop app or a hosted React app in Foundry ?

My thoughts:

- Downloading pictures in advance could be an option

  - An Agent could reach out to the wild internet to download the pictures, however agents are not possible in this particular setup, for other reasons.

  - an External transforms could download the pictures, but there would be an issue with the egress, which can’t be wild-cards.

- Using a proxy service of some kind - so that there is only the proxy service to whitelist/create egress for. Having or finding such service is however non-trivial.

Other thoughts ?
