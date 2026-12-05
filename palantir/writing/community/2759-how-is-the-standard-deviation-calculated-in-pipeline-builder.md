---
title: "How is the standard deviation calculated in Pipeline Builder?"
source_url: "https://community.palantir.com/t/2759"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3002e0b59d9baf8354bfe6bbd873cb2ea09271dc990af07be9c346f780d5d54c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# How is the standard deviation calculated in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-03T16:14:11.844Z updated=2025-02-03T16:14:11.844Z -->

Standard deviation can run on Populations or Samples.

The actual calculation differs (using N vs N-1) hence changing the actual final result.

Is Pipeline builder using one or the other ? Is it possible to tweak/configure this ?
