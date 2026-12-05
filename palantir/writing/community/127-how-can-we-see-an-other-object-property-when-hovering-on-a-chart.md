---
title: "How can we see an other object property when hovering on a chart?"
source_url: "https://community.palantir.com/t/127"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83f33bf231f972857908b7aa4ba8b261b1ee928f1f6ff26f630200790101e474"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can we see an other object property when hovering on a chart?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-18T19:14:26.429Z updated=2024-04-18T19:14:26.429Z -->

We have a basic chart in workshop, when we hover the lines on the chart we would like to be able to see an other property on the object. Currently the only property we can see is the primary key but we would like to see an other property when we hover on the chart. How can we make this happen please ? We do not find a way to pick which property to show when hovering on the chart. Thanks for your help !

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-19T14:36:12.338Z updated=2024-04-22T12:36:37.737Z -->

hi, Workshop charts aggregate data / objects. That is if you have 100 objects like “books” and you plot them on the chart, you can select:

- a property to group the data by (required)

- another property to create series based on it (optional)

- aggregations on the grouped data

as data is aggregated on a chart, only the properties used in aggregation can be displayed on the chart and other properties cannot be displayed

For more information about charting configs see [https://www.palantir.com/docs/foundry/workshop/widgets-chart/](https://www.palantir.com/docs/foundry/workshop/widgets-chart/)
