---
title: "How do I send a foundry notification every 3 hours where the recipient is based on an object property"
source_url: "https://community.palantir.com/t/446"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fa76b65f89ba1143ce369dbbf124560f173337d2b240863c0808aefe2786739a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# How do I send a foundry notification every 3 hours where the recipient is based on an object property

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-17T15:54:53.322Z updated=2024-06-17T15:54:53.322Z -->

I have objects with a status field, and when the status field is pending, I need to send an email every 3 hours.  The email recipients should depend on an object parameter from each object.

I don’t want to batch all the objects together since the recipients will be different for some objects, but I want to batch the objects together where the recipients are the same.

If this isn’t possible with automate or another native tool, I’m fine doing this via data-connections or external transforms as well, but I would love some reference code if this is the case.
