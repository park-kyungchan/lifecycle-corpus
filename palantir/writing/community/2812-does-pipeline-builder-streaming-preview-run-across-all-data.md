---
title: "Does Pipeline Builder Streaming Preview Run Across All Data?"
source_url: "https://community.palantir.com/t/2812"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cf3df2601be967a2f329617ddefc615574bcb7c5d468a15c4b6495c8e0878d86"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Does Pipeline Builder Streaming Preview Run Across All Data?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-07T07:27:00.540Z updated=2025-02-07T15:25:45.908Z -->

My understanding is that for Pipeline Builder batch pipelines, unless a sampling strategy is configured, the full input dataset is always in scope for the calculation of output previews.

Do output previews for streaming pipelines work the same way? I’m asking this question because we have a streaming pipeline that just filters data to rows for which a string column starts with a particular substring, and the Pipeline Builder output preview shows zero rows, but actually running the stream produces a nonzero amount of rows. This seems inconsistent with the documented behavior for batch pipelines, and we’re trying to determine if this is within the scope of expected behavior for streaming pipelines.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-07T15:14:09.226Z updated=2025-02-07T15:14:09.226Z -->

Hey! Can you tag in streaming on your post?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-07T15:45:36.833Z updated=2025-02-07T15:45:36.833Z -->

Hey there! Streaming preview works by only running some number of sampled records through the pipeline. Depending on the data-shape or filtering, it is possible that the preview output is not representative of what the actual will be.

There is the concept of pipeline builder unit tests, where you can provide specific input you want to run, and it is possible to validate the output against expected results that way. That may be of interest for you.
