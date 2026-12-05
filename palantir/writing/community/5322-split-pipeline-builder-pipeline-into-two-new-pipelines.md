---
title: "Split Pipeline-Builder pipeline into two new pipelines"
source_url: "https://community.palantir.com/t/5322"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a15a9032ffad98094d96533f2c1b01df47237ad71d7aea5be6b584c188188f1c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Split Pipeline-Builder pipeline into two new pipelines

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-24T12:00:55.677Z updated=2025-10-24T12:00:55.677Z -->

**Context:** I have a Pipeline Builder pipeline, with two fully independent paths. To enable a partial migration to lightweight transforms, I want to split the pipeline into two pipelines. The output datasets are used by a larger set of transforms, because of that I would love to maintain the same outputs.

**Question**: What is the best approach to spilt a builder pipeline and main the same output datasets?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-24T13:58:59.241Z updated=2025-10-24T13:58:59.241Z -->

Great that you want to migrate to lightweight!

I would copy and paste one of the paths into a separate pipeline builder file, and then you should be able to choose to overwrite the original output before you deploy (see screenshot below). Make sure what you move over is also deleted from the original pipeline.

[![Screenshot 2025-10-24 at 9.58.16 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5a9a67e455ddc16505dd66eb05d2cdb6ffd44f35_2_475x500.png)Screenshot 2025-10-24 at 9.58.16 AM852×896 60.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5a9a67e455ddc16505dd66eb05d2cdb6ffd44f35.png)
