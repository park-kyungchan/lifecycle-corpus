---
title: "Carbon landing page in Workshop"
source_url: "https://community.palantir.com/t/3457"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b9b44a6fedbecb00824a41f272c62c8b5fa57c4021a1e6f16fb1f3331991071d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Carbon landing page in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-09T09:28:21.678Z updated=2025-04-09T09:28:21.678Z -->

Hello,

We are working on a Workshop module that will serve as the landing page in a Carbon workspace. It contains certain dynamic elements that we want to appear next to the typical Carbon elements. We basically want something that is very close to a regular Carbon landing page, except one or two of the columns contain dynamic Workshop sections.

How can we add or emulate Carbon menu items that link to Workshop modules, objects and URLs in Workshop? The look and feel of regular Carbon is quite nice:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f48db6eb2dd43d70a9ad3a08ec36b4bb43b057fc_2_690x432.png)image1637×1025 160 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f48db6eb2dd43d70a9ad3a08ec36b4bb43b057fc.png)

The closest seems to be an object list with an object type that represents menu items, which is a bit hacky but might work. However, it doesn’t seem possible to do arbitrary “on select” actions, like open a different Workshop module for each item. How can we accomplish this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-09T12:24:16.833Z updated=2025-04-09T12:24:16.833Z -->

The [Resource List widget](https://www.palantir.com/docs/foundry/workshop/widgets-resource-list) is your best starting point for trying to replicate the functionality of the Carbon home page items. If you find any feature gaps feel free to call them out as feature requests, ideally in separate posts!
