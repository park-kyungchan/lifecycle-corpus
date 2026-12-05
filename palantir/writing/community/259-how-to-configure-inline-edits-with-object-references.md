---
title: "How to configure inline edits with object references?"
source_url: "https://community.palantir.com/t/259"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d8ebeb75d18da32938d9561bcfd562bc448a84cee01736ed7f71e28b33ae56c1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How to configure inline edits with object references?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-22T11:26:32.858Z updated=2024-05-22T11:26:32.858Z -->

Is it possible to mark a property of an object as object reference (PK of some other object)? I want to enable inline edits for a property and the set of possible values comes from a catalog (another object in the ontology). I can set the action parameter to be an object reference to the catalog object type but I can’t set a default value because the property in the object is not of the the same type (property in object is string and the parameter is an object reference)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-22T12:13:38.265Z updated=2024-05-22T12:13:38.265Z -->

Hey @user! This is unfortunately not supported at the moment. We are aware this is a requested feature and it’s on our roadmap.
