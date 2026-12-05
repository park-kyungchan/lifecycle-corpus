---
title: "Can you create an outside object with an inline edit?"
source_url: "https://community.palantir.com/t/1040"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c0dd2403b9448d648378d3b9d185b92931d8ffe2cc18c238b6f3903ac3713c5b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Can you create an outside object with an inline edit?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-15T14:07:22.788Z updated=2024-08-15T14:07:22.788Z -->

Hi all – when the end-user makes an inline edit to Object A, they want it to also trigger the creation of Object B, a historical object for record-keeping of edits across a variety of objects in a workflow. Is that possible? I understand that I could make an action log, then feed the action log into a pipeline that feeds into a backing dataset for Object B (or maybe even do something with automation when Object A’s dataset is modified) – but I’d ideally like to keep things simple/immediate and just have one inline edit action with a second rule to also create Object B
