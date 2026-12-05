---
title: "Permissions for end user to no longer have LanguageModelService:UseModelPermissionDenied"
source_url: "https://community.palantir.com/t/5260"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9cbddcb888316bc10c9fd02e15d5dfb8601010a44ad8d39f2d60e23b7a73f5bd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Permissions for end user to no longer have LanguageModelService:UseModelPermissionDenied

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-15T19:41:50.284Z updated=2025-10-15T19:41:50.284Z -->

I have an end user the needs to upload a pdf to a media uploader in workshop which is then transferred to a media set which will be then be utilized by an AIP logic app to extract text using an llm. Currently they have editor level permissions (set by someone else on my team) of the project directory where both the app and the AIP logic function reside. However, they still got a PERMISSION DENIED (LanguageModelService:UseModelPermissionDenied). What steps do i have to take in terms of giving them access to using the llm to actually extract the text?
