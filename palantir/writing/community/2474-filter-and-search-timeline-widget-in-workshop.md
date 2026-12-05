---
title: "Filter and search timeline widget in workshop"
source_url: "https://community.palantir.com/t/2474"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8cd602da4887c590a3616b6cc345fa04f05fab638d6a641e5e211e6a6651d360"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Filter and search timeline widget in workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-08T22:18:53.368Z updated=2025-01-08T22:18:53.368Z -->

Is there a way to filter and/or search through the timeline widget in workshop similar to how it can be done in Hubble?

![image](https://canada1.discourse-cdn.com/palantir/original/2X/d/d947175c622fbc08f95197f9de9790aedeb1b870.png)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-01-09T09:35:49.684Z updated=2025-01-09T09:35:49.684Z -->

The Timeline widget is populated by an an object set variable. Like other workshop widgets - charts, tables, object lists - the general pattern is to use the various [filter widgets](https://www.palantir.com/docs/foundry/workshop/widgets-filtering/) to create a filter variable, which is then applied to the object set variable backing the timeline visualization.

If you want behavior similar to Object Explorer - at least if you’re referring to the search bar filtering - then you can use the [Exploration Search Bar](https://www.palantir.com/docs/foundry/workshop/widgets-exploration-search-bar/) widget to create that experience.

Depending on the experience you’re looking to create, I might consider using a horizontal chart of some kind to display an aggregated “timeline” of the data in question along with an Exploration Search Bar. The Chart can provide intuitive time range filtering - the user can, for instance, drag to draw a box around a date range and have that populate an output filter, and the Search Bar allows for completely flexible filter definition without giving screen space to a dedicated Filter List. The output filter variables from those two widgets could both be applied to the Timeline widget input object set variable, which would serve as a “detail” view of the resulting events.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-09T21:59:19.841Z updated=2025-01-09T21:59:19.841Z -->

In this case the object set contains multiple object types so it doesn’t seem I can use “Exploration Search Bar”. What I’d really like is to make an object set with the 10 or so objects and have them all populated in the timeline and then the user can select to remove some of the object types from the object set. This is possible in Hubble.
