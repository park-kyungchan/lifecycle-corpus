---
title: "Code Workspace - How to import a library that requires a jar?"
source_url: "https://community.palantir.com/t/4495"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "278c5b41c303843dfdfaae543bc93578166759a716044f0ed35ae1b06f0f95d6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Code Workspace - How to import a library that requires a jar?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-15T09:32:31.102Z updated=2025-07-15T09:33:59.399Z -->

I have a library that requires a jar to be installed. How can I install and use such library in code workspace ?

For example: Graphframes

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-17T12:17:41.773Z updated=2025-07-17T12:17:41.773Z -->

While maestro (the Code Workspace package manager) does not support JARs at the moment, you could try uploading your JAR to a dataset and downloading the dataset files to your workspace
