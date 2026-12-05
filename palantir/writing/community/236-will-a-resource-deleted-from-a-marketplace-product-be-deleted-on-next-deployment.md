---
title: "Will a resource deleted from a Marketplace Product be deleted on next deployment?"
source_url: "https://community.palantir.com/t/236"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9b6df9c2cc12cf813ace42f1200b34abc455171ad27cd8a05215d2ad736a548b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Will a resource deleted from a Marketplace Product be deleted on next deployment?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-16T10:25:01.834Z updated=2024-05-16T10:33:54.508Z -->

I’m having a marketplace product which included 2 resources (e.g. 2 schedules)

I’ve upgraded the product and removed one of the resource. Now my product include 1 resource (e.g. 1 schedule).

Question: On next deployment, will the removed schedule be deleted ?

Is the behavior different in bootstrap vs production mode ?

How can I delete a resource if the product was deployed in production mode ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-17T11:14:57.776Z updated=2024-06-17T11:14:57.776Z -->

Thank you for the feedback! The current behaviour is that the orphaned resources will not be deleted. We are working on providing support to optionally clean up orphaned resources soon. There is no first class way to do so now, you must do so manually and unlock your project if necessary.
