---
title: "Pipeline Builder: Re-using data expectations for multiple transforms"
source_url: "https://community.palantir.com/t/5317"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c4ad19158b42f4cbcc47f0e7f11baf3501c5f45248c367045511856ca0bea86e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline Builder: Re-using data expectations for multiple transforms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-23T19:29:42.036Z updated=2025-10-23T19:29:42.036Z -->

Is there a way to define a pipeline builder data expectation in one place and re-use it across N pipeline transforms?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-23T19:30:31.772Z updated=2025-10-23T19:30:31.772Z -->

If the expectation is on the output, you can copy and paste the output nodes and the expectations should also copy over + persist
