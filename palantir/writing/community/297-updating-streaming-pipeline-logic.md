---
title: "Updating Streaming Pipeline Logic"
source_url: "https://community.palantir.com/t/297"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ac19915cafba17dc89d6d01d48355bb9a11f30f06baf1a1930cef3f2fdd2868e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Updating Streaming Pipeline Logic

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:39:58.625Z updated=2024-05-31T15:39:58.625Z -->

I have a streaming pipeline that applies a filter on a stream and produces a time series sync. I want to remove the filter, and redeploy the pipeline, however, I would like to avoid replaying the whole stream, as it would take a while and I am happy with the filter not being applied for future data only. Is this the expected behaviour if I don’t select “replay on deploy”, or will not replaying the stream cause the existing output data to be lost?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-31T16:21:48.514Z updated=2024-05-31T16:21:48.514Z -->

Hi! If you do not press replay then the output dataset is not reset. Therefore, the behavior you mention will persist, i.e. the filter will not be applied to future data only.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-03-12T11:36:59.253Z updated=2025-03-12T11:36:59.253Z -->

If you’re unable to replay then adding null values to the columns that are dropped is one way to tackle this problem. Nulls are very cheap to store at rest so very little additional cost is added. The alternative is to replay and build as a snapshot since this is a breaking change to the schema.
