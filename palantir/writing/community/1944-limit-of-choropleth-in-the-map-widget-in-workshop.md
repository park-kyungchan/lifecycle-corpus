---
title: "Limit of choropleth in the Map widget in Workshop"
source_url: "https://community.palantir.com/t/1944"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "30f24125fce7392a9ab999366b83b0de4ff32380c79756e26a56b1d1ea614a41"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Limit of choropleth in the Map widget in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-20T15:43:06.393Z updated=2024-11-20T15:43:06.393Z -->

When setting up a map with choropleth layers in Workshop, I get the below warning:

```
Warnings
* Not viewing all data for [REDACTED Object Type] choropleth layer
(50,123 additional [REDACTED Object Type] not currently visible)

```

Is it possible to change this limit ? To load all the choropleth layer ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-06T20:29:03.046Z updated=2025-02-06T20:29:14.342Z -->

Not directly within the Workshop map widget. I’d recommend trying the new choropleth capabilities within the Map Application Template widget: [https://www.palantir.com/docs/foundry/map/visualize-choropleths](https://www.palantir.com/docs/foundry/map/visualize-choropleths)
