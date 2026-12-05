---
title: "How to create Vision-LLM API that directly accepts image data"
source_url: "https://community.palantir.com/t/3910"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "07f9403a7e9e51aec11a1dc115469b4946110a2411a9f34c2c91d3be13fd41fb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How to create Vision-LLM API that directly accepts image data

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-19T06:28:39.051Z updated=2025-05-19T06:30:06.920Z -->

Hi there, I’m trying to create a vision-LLM workflow that I can use from outside Foundry by calling an API and supplying the image as input.

More specifically it would be nice if we could pass in the image data directly without uploading to Foundry via attachments or media sets.

Is there an easy way to build something like this? The approach I was thinking was creating an AIP Logic function or typescript/python Function and exposing that using OSDK.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-19T14:28:02.846Z updated=2025-05-19T14:28:02.846Z -->

First class base 64 media support in Logic has been something on our radar. We are currently tracking adding support for base64 media in Logic. So ideally in the near future, you would be able to pass a base 64 media string into a Logic function, directly perform transformations, and send to a vision model.

For now, as said above, using functions would probably work best here.
