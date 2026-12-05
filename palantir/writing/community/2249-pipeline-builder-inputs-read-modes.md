---
title: "Pipeline builder inputs read modes"
source_url: "https://community.palantir.com/t/2249"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b7a329b574b6c902edac6c347b00d319429e3aa919b06201091d52b33c12a4ea"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Pipeline builder inputs read modes

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-17T15:18:23.388Z updated=2024-12-17T15:18:23.388Z -->

Are custom read modes such as `previous` supported in pipeline builder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-17T15:22:55.562Z updated=2024-12-17T15:22:55.562Z -->

Hey @user, Pipeline Builder supports custom output write modes, but we currently don’t support custom input write modes if you’re talking about reading in the previous transaction of any dataset and using it within your pipeline

Screenshot of the output writemodes:

[![Screenshot 2024-12-17 at 10.22.02 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6776cefaf3597493163e038ada6b8e24cf6ca91a_2_690x339.png)Screenshot 2024-12-17 at 10.22.02 AM932×458 41.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6776cefaf3597493163e038ada6b8e24cf6ca91a.png)

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-12-17T15:24:37.718Z updated=2024-12-17T15:24:37.718Z -->

Hi @user ,

You cannot use previous like in a transform, but a lot of different cases are covered already in the “Configure write mode” section when parametrizing your output in Pipeline Builder that allows you to interact with previous transactions.
