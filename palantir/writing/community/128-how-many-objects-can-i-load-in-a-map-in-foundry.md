---
title: "How many objects can I load in a map in Foundry?"
source_url: "https://community.palantir.com/t/128"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e8a1d7785c8170d210b0a63c58d4d8143f841c1d34e8e5d2f9b59415b73a8511"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How many objects can I load in a map in Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-19T08:01:22.143Z updated=2024-04-19T08:01:22.143Z -->

I want to display a lot of objects on a map. Those objects are points and some other objects are lines.

When I try to load them in Workshop, Contour Dashboard, etc. I get a warning that only the first 1k objects are displayed. Is there a way to have more objects than this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-19T08:10:52.893Z updated=2024-04-19T10:10:48.678Z -->

There are multiple places where objects can be seen on a Map in Foundry:

- Contour’s [Map widget](https://www.palantir.com/docs/foundry/contour/boards-map/)

- Workshop’s [Map widget](https://www.palantir.com/docs/foundry/workshop/widgets-map/)

- The [Map application](https://www.palantir.com/docs/foundry/map/overview/) (which then can be embedded in Workshop and templated - so you can provide a set of object as input, get the selected objects as output, etc.)

Different limits applies.

*Note: you can as well see a map in other places, like Pipeline Builder’s [Map preview](https://www.palantir.com/docs/foundry/pipeline-builder/transforms-geospatial/#preview-transform-results) but are rather development tools*

**For Workshop**

Objects loading is configured per layer.

For a given layer, Objects are loaded “per page”, and one page is limited to 1k objects.

You can configure the number of pages that are loaded. You should be able to raise it to 10 pages maximum, so, 10k objects can be loaded for a given layer.

[![image](https://canada1.discourse-cdn.com/palantir/original/1X/e3795ab8cd2b085992be05931523077cccd3bf3e.png)image666×506 28.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/e3795ab8cd2b085992be05931523077cccd3bf3e.png)

**For the Map application (embedded in Workshop or now)**

When you search for Objects to add, the Map application will limit the user to load objects 1k at a time. This threshold is a [controlled in Control Panel](https://www.palantir.com/docs/foundry/map/control-panel/#configure-data-loading). You can raise this limit so that one user can add more objects “in one go” via the search in the Map application.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/234b7ae5c02272e05c6714ce40ecfebaa53e519b_2_690x310.png)image1076×484 20.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/234b7ae5c02272e05c6714ce40ecfebaa53e519b.png)

You should be aware that the more objects are loaded in one go, the more pressure this creates on the client-side, which might lead to degraded performances. The complexity of the geometries, etc. will influence the exact limit would should bump it to (e.g. 10k vs 40k vs … )

**High scale mode**

There is a way to [display even larger scales](https://www.palantir.com/docs/foundry/map/objects-high-scale/) (e.g. M), which leverages OQL. This is currently (April 2024) a beta feature and might not be available on all Foundry enrollments.
