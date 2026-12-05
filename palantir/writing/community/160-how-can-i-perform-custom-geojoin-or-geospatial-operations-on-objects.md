---
title: "How can I perform custom geojoin or geospatial operations on Objects?"
source_url: "https://community.palantir.com/t/160"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "74639539488ea96ac76359d56bcc37281b09198b3367fb6e49a215a0054c6edc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I perform custom geojoin or geospatial operations on Objects?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-26T07:24:10.537Z updated=2024-04-26T07:24:10.537Z -->

I would like to perform geojoins and geospatial operation (intersections, distances, etc.) between objects instances.

How can I perform this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-26T07:25:40.514Z updated=2024-04-26T07:25:40.514Z -->

You can use Functions on Objects, see the [API definition](https://www.palantir.com/docs/foundry/functions/api-object-sets/).

The following operations should be relevant and can be called on your objects, like any other filtering etc.

```
* Geohash properties support .withinDistanceOf(), .withinPolygon(), and .withinBoundingBox() filters.
* GeoShape properties support .withinBoundingBox(), .intersectsBoundingBox(), .doesNotIntersectBoundingBox(), .withinPolygon(), .intersectsPolygon(), and doesNotIntersectPolygon() filters.

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-26T16:43:07.106Z updated=2024-04-26T16:43:07.106Z -->

Hey Vincent, wanted to also flag that if you are able to precompute these outputs, we have many of these geospatial capabilities built into pipeline builder, allowing you to run this computation as part of your data ingestion workflow!
