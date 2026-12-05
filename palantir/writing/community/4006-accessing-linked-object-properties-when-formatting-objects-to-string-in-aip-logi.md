---
title: "Accessing linked object properties when formatting objects to string in AIP Logic"
source_url: "https://community.palantir.com/t/4006"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ba484107547bcf2d22135d3a0f0e09a4bae38a83c4370a51340da3e29efd7ea7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Accessing linked object properties when formatting objects to string in AIP Logic

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-27T14:49:21.303Z updated=2025-05-27T14:49:21.303Z -->

I’m curious if anyone has a good workaround here without going to write a function (which I expect I’ll do):

I’ve got an object set that I want to format as a string for input to the Use LLM block, but one of the properties I need to access is on the other side of a 1:1 link. It’s not accessible directly in the **Print object set as formatted string** board, but I’m curious if anyone has done anything clever with a Loop control flow or some other approach?
