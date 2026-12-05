---
title: "Workshop map - Overlay geometric areas and allow dynamic intersection selections"
source_url: "https://community.palantir.com/t/5802"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-01-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9c1730801c623380f66b2d695b8f1741194a4e7180d9a66a0210a32adc34e06c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Workshop map - Overlay geometric areas and allow dynamic intersection selections

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-01-09T11:46:19.376Z updated=2026-01-09T11:46:19.376Z -->

How do I build an workshop map-based app that allows users to

a) see the intersection of locations with circular areas (each called a “blast zone”) with predefined centroids

b) select a blast zone to see aggregated metrics about the locations it intersects

I have a map with layer for the locations using Geopoint types in my OT.

Now I want to overlay 10 blast zones with predefined centroids and 10km radius.

AIP Assist recommends using “vector layers and add your circle data as a GeoJSON File or Dataset GeoJSON File”, also noting that PB has a geometry buffer function handy for calculating the geojson properties.

That’s a lot for me to discover and experiment with, so I want to make sure I am on the right track.
