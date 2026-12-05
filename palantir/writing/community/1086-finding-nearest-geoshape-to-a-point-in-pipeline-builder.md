---
title: "Finding Nearest Geoshape to a Point in Pipeline Builder"
source_url: "https://community.palantir.com/t/1086"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b4d25d83637ea129357c1f72175e6bf4fdffea561fbf1e3b810595e06e68deac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Finding Nearest Geoshape to a Point in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-20T18:31:28.055Z updated=2024-08-20T18:31:28.055Z -->

In Pipeline Builder, I know I can use KNN joins to find the closest points to a geoshape. However, is there a way to find the nearest geoshapes to a point? What is the best recommended way of doing this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-20T19:23:26.294Z updated=2024-08-20T19:23:26.294Z -->

There’s a few ways, if the geometries are relatively small, you could compute centroids and then use a simple geo-join to find the nearest.

If that’s not enough, you could do it in two steps, explode geo array to get all the points, and then use a join and then that creates a mapping between a point and it’s nearest points which are parts of a geoshape.
