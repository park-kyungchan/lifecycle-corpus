---
title: "Using String Array in Metric Cards"
source_url: "https://community.palantir.com/t/660"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "67e033c9ae11f464b7e747c588cf5bc8c7537029cff96b3771b6b5fe1cf9427f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 5 regular posts); usernames omitted."
---
# Using String Array in Metric Cards

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T11:16:57.935Z updated=2024-07-23T08:35:59.526Z -->

Hi,

I am trying to use string array in metric cards. However, I was not able to find a way to display it.

- Metric Card widget is expecting a string variable.

- I tried to convert the string array to a string via “variable transformation” but I was not able to find a way to do it.

Bottom-line is, how can I display a string array property of an object in metric cards?

Thanks,

Baris

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-09T14:47:44.275Z updated=2024-07-09T14:47:44.275Z -->

There is currently no way to create a string variable from a string array using variable transforms. You could use a function backed string variable: https://www.palantir.com/docs/foundry/workshop/functions-use/#function-backed-variables-in-workshop
