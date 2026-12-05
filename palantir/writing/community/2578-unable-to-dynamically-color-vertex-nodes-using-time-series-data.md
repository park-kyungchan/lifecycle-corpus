---
title: "Unable to dynamically color vertex nodes using time series data"
source_url: "https://community.palantir.com/t/2578"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d1b6269f1c19809ad88f5bee83a73cf5bff6404eec9d02df66ab4ac8656a513e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Unable to dynamically color vertex nodes using time series data

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-20T00:43:19.350Z updated=2025-01-20T00:43:19.350Z -->

Hello,

I am trying to dynamically color nodes using time series data and want to see the nodes’ color changes as I slide along the timeline. However, I am encountering some difficulties in making this work.Currently, it seems that the most promising approach is to use the “Fill Color - Color by Measure” feature. Is this correct?I followed [the doc](https://www.palantir.com/docs/foundry/time-series/sensor-object-end-to-end-ontology) and set up a sensor object type (machine sensor) for my root object type (machine). This sensor object type includes the time series property that I want to use to color my nodes.

However, in Vertex, it still displays “No measures”.

Could you help me debug this issue? Is there something I might have done wrong?

Thanks

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/7/71d1ead187ecae5be3def7b2d8631dd83d8b2c04.png)image624×176 8.16 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/71d1ead187ecae5be3def7b2d8631dd83d8b2c04.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-20T13:24:57.096Z updated=2025-01-20T13:25:29.289Z -->

I figured this out myself – the way I made it work is, instead of selecting Color by Measure, select Color by property and choose the time dependent property. But I am not exactly sure why this works but choosing measure doesn’t so I am going to leave this thread open
