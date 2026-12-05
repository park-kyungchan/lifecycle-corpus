---
title: "Incremental OCR in pipeline builder"
source_url: "https://community.palantir.com/t/242"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dd58bcefe6e02e507ba900f6e8759c5c6699536101dfa6fdf7a86d7beded4247"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Incremental OCR in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-17T14:35:43.293Z updated=2024-05-17T14:35:43.293Z -->

Im looking to run OCR in pipeline builder but am running into issues around scale. The input to my pipeline is a media set! Is there a good way to make sure that I am only running OCR on newly added files in some incremental fashion, or to just make sure that I am not re-running it on the same files.

Thank you!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-17T14:37:58.661Z updated=2024-05-17T14:37:58.661Z -->

Hey @user! Right now this isn’t supported in Pipeline Builder for OCR
