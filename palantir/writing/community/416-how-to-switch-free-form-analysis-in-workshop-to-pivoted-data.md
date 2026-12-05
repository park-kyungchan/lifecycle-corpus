---
title: "How to switch Free Form Analysis in workshop to pivoted data?"
source_url: "https://community.palantir.com/t/416"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fc4609bc3a8c70ebf6629d751b6b2450897605adcd480269a0d8618f0c1bdbf9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to switch Free Form Analysis in workshop to pivoted data?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T18:13:42.357Z updated=2024-06-11T18:13:42.357Z -->

In Contour, when we insert a pivot table, user has the ability to switch to pivoted data, meaning downstream widgets will use the already aggregated information as input.

Can I achieve the same in Free Form Analysis widget in Workshop?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-13T10:07:43.463Z updated=2024-06-13T10:07:43.463Z -->

The **Free-form Analysis widget** in Workshop enables users to independently investigate object data with flexibility, within the framework of the Workshop application. It does include a Pivot Table card that allows you to display data aggregations from an object set in a table.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-13T15:50:46.782Z updated=2024-06-13T15:50:46.782Z -->

While the **Free-form Analysis widget** does have a pivot table, it is not currently possible to switch to pivoted data like in Contour.

To achieve this workflow you would have to click the “Open analysis in Quiver” button, where you could achieve this by selecting “Convert → Transform table from pivot table” in the next actions from a pivot table.
