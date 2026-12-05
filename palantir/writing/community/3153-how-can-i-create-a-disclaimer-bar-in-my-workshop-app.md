---
title: "How can I create a disclaimer \"bar\" in my workshop app?"
source_url: "https://community.palantir.com/t/3153"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "eb9664c91a9f6c153d8d886c14be9047a1034c8c4e6c26eee8d1a1afab9efb21"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I create a disclaimer "bar" in my workshop app?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-13T13:19:26.930Z updated=2025-03-13T13:19:26.930Z -->

I want a disclaimer bar in my workshop app which is a text with background colour either across the entire workshop app or within a section.

Ideally it supports markdown/links as well.

How can I do this in Workshop?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-13T18:44:01.387Z updated=2025-03-13T18:44:01.387Z -->

In the [Examples](https://www.palantir.com/docs/foundry/getting-started/start-with-examples) app there is a reference module on creating conditional banners and callouts that has some patterns to explore.

The normal pattern would be to use a Section with a Callout Header style and either set the height of the container such that only the header shows - with short text in a markdown widget directly in the header - or if you need to show longer text, have the markdown widget in the container body. I think this is preferred from a UX standpoint as having long-running text on a colored background is an accessibility flag and generally challenging to read.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/315ad6d4a5495796d1eceae9bab291bec320b6c8_2_690x277.jpeg)image1908×768 169 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/315ad6d4a5495796d1eceae9bab291bec320b6c8.jpeg)
