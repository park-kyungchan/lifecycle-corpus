---
title: "Pipeline Builder URL to Screenshot Functionality"
source_url: "https://community.palantir.com/t/2525"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "77119974139c487e103f88f550bfa5ffae04f7f9b3e4a836673e39cf360e6d76"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline Builder URL to Screenshot Functionality

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-13T17:48:02.136Z updated=2025-01-13T17:48:02.136Z -->

Is there any off-the-shelf functionality in pipeline builder to convert a column containing publicly accessible URLs to persist the respective screenshots of the rendered contents? This would be helpful when we have web browsing data and can quickly extract screenshots of the URLs visited during a single visitor’s browsing session for the client to review visually in some UI.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-13T18:28:31.227Z updated=2025-01-13T18:28:31.227Z -->

Hi John. There is currently no built-in transform in Pipeline Builder that makes external API calls (i.e. visit an external website). Something you *could* do, is build out an external transform UDF in code repos which grabs data (as images) from the external URLs in the input data. Then, you should be able to import and use such a UDF in Pipeline Builder.
