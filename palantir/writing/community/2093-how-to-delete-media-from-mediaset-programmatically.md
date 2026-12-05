---
title: "How to delete media from mediaset programmatically?"
source_url: "https://community.palantir.com/t/2093"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "da301e706c66283ccbb8add328772ad23532f604793855da003f7df0a5e73bf7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to delete media from mediaset programmatically?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-04T12:08:08.119Z updated=2024-12-04T12:08:08.119Z -->

I have a mediaset where my users I uploading files.

From time to time, users make mistake. They upload the wrong file, which wasn’t supposed to be uploaded, and we want to have a way to delete the uploaded file.

How can they “autonomously” delete the wrongly uploaded files ? Is there a way to programmatically (e.g. via an Action, from an Object, etc.) delete the wrong files ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-12-04T17:30:40.989Z updated=2024-12-04T17:30:40.989Z -->

In the UI of mediaset, you can click a “delete” button to delete a particular media of a mediaset.

It should be possible to create a webhook that hits this API endpoint, which then can be triggered from Action/Functions.

Of course, as this is an undocumented API this is subject to break without warning and you should use that at your own risks.
