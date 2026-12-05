---
title: "How can I move the current view to a specific bounding box in Maps?"
source_url: "https://community.palantir.com/t/1637"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b74f3f1962e4e33eb50b3cb2143f422afe9924e632f4a76e0d0833125393bbad"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I move the current view to a specific bounding box in Maps?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-24T15:56:33.783Z updated=2024-10-24T15:56:33.783Z -->

When users are selecting a few objects, I want the map to zoom to the superset polygon of the polygons on the map automatically.

How can I achieve that with the map widget in Workshop ?

With the map app ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-24T16:24:33.268Z updated=2024-10-24T16:24:33.268Z -->

Using the Map application template widget in workshop, there is a “zoom to object set” variable that you can specify. The map will fly / zoom so that the objects that are in that object set are visible on your map.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-24T16:29:41.984Z updated=2024-10-24T16:29:41.984Z -->

And Workshop’s Map widget has a Map viewport configuration section (see Map viewport in the [core configuration](https://www.palantir.com/docs/foundry/workshop/widgets-map/#core-configuration)):

- **Map viewport:** You can choose to either have the map automatically zoom to fit the bounds of the visible data, or have a preconfigured viewport used on the initial load of the map.

  - **Zoom to fit:** The map will automatically zoom to fit the bounds of the visible data, and will adjust to accommodate changes in data (for instance, as a result of filtering).

    - **Max zoom to fit level:** This sets the maximum zoom level for the map’s auto-zoom.

  - **Initial viewport:** Preconfigured viewport shown on initial load; when using this setting, the map’s viewport will not be reset unless the page or tab is reloaded.
