---
title: "Pipeline Builder Aggregations"
source_url: "https://community.palantir.com/t/243"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4cf127cecaae99e6c94f473f403b6bc62abada617d35256cf4c5398de44de118"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Pipeline Builder Aggregations

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-17T14:39:43.418Z updated=2024-05-17T14:40:03.463Z -->

Hey, I’m performing an aggregation on a column to get the sum of another column (Double) and collect values in an array, and it seems like there’s an additional value being appended to the arrays that doesn’t exist in the dataset. Could someone help me debug this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-17T14:43:42.394Z updated=2024-05-17T14:43:42.394Z -->

Is this happening in previews or in a build?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-17T14:45:40.649Z updated=2024-05-17T14:45:40.649Z -->

it’s happening in both

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-17T14:47:16.967Z updated=2024-05-17T14:47:16.967Z -->

Hey Clara! Do you have a repro or an example you could show us?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-05-17T15:25:02.015Z updated=2024-05-17T15:25:02.015Z -->

I’ve repro’d it but the error doesn’t persist (perhaps because of the size of the dataset)
