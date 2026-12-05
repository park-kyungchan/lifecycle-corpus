---
title: "How can I use MapBox Identifiers in the Map application (template, layer ...)?"
source_url: "https://community.palantir.com/t/140"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "820f539cc002a51fec92e63094847450e2089e153240f679649a94196f21cd07"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I use MapBox Identifiers in the Map application (template, layer ...)?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-23T06:46:25.647Z updated=2024-04-23T06:46:25.647Z -->

I’m currently using the [Workshop’s map widget](https://www.palantir.com/docs/foundry/workshop/widgets-map/) to display my objects, which have mapbox identifiers.

For some reason - like having more flexibility and factorizing specific layers and maps, having auto search-arounds etc. - I would like to display the same objects on a [Map application Template](https://www.palantir.com/docs/foundry/map/templates/).

How can I use the mapbox identifiers as a way to display my objects on the map application ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-24T12:20:28.314Z updated=2024-04-24T12:21:07.247Z -->

The Foundry Map Application does not support using Mapbox identifiers to render boundaries. If you want to render boundaries, you’ll need to provide your own geospatial data via a geoshape property.
