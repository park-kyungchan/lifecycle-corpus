---
title: "Optimize Workshop performance - Load less rows in a Workshop Table?"
source_url: "https://community.palantir.com/t/3854"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "faa24dec6a746d8cddecd5a6c8e7c55b222688147766b920f6016109cbc04ef6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Optimize Workshop performance - Load less rows in a Workshop Table?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-13T17:33:55.899Z updated=2025-05-13T17:33:55.899Z -->

I created a workshop that is basically made from a massive Object Table.

Even if this Object Table is dynamically loaded, it can get quite slow with additional function-backed columns, etc. on the first load.

Is it possible to limit the loaded object to N (being configurable) ? For example for the object table to load only the first N objects and to page the table N by N like in Slate ?

It seems to be related to the size of the screen instead, which makes the experience different for different users.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-13T19:59:30.849Z updated=2025-05-13T19:59:30.849Z -->

The object table is loaded in pages, and the page size is not configurable by Workshop module builders. Currently the object table will load 50 objects at a time, possibly loading more objects as needed to fill the table.

If any linked object property columns or function backed columns are present, or multiple time series property columns are present, the page size will be reduced to load 10 at a time.

The same “load pages until the table is full” behavior will apply when using those more expensive columns and the smaller page size. If you are seeing multiple pages of objects being loaded, you could try increasing the size of each object table row, or put the object table in a section with a constrained height.
