---
title: "Transform input number recommended limit"
source_url: "https://community.palantir.com/t/2283"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dc4cc80f7b87bdb93ab58a346aa66485a756cb9475636659bb5119b8a3b5ceb5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Transform input number recommended limit

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-20T11:01:12.413Z updated=2024-12-20T11:01:12.413Z -->

Is there a transforms input number approximate limit we should avoid getting over ? I am building a union that’s meant to scale and we could potentially reach thousands of inputs. Although they will be light and I will use the union_many from transforms.verbs.dataframes, would you recommend to split the transform and union intermediate unions, or should I not worry about that ?
