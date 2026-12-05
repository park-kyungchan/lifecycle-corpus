---
title: "Add a value to a map in streaming pipeline"
source_url: "https://community.palantir.com/t/3145"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "59dc0f8f2cb7a43fc86b198f9b3dc27ec04bed7c87b266f2ea89ee4381171661"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Add a value to a map in streaming pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-12T21:00:10.449Z updated=2025-03-12T21:00:10.449Z -->

I have a streaming pipeline where one of my columns is a `Map<String, String>` I would like to add a new value to this map, but there does not seem to be an expression that accomplishes this. Am I missing something?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-14T14:46:01.517Z updated=2025-03-14T14:46:01.517Z -->

Hi @user, we don’t have an expression / transform that supports exactly this.

A workaround may involve exploding your map, and then re-grouping with added key/value pairs.

Is this an expression you’d like to see supported? We can add it as a feature request.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-03-14T14:53:19.843Z updated=2025-03-14T14:53:19.843Z -->

Yes I think add/remove/update values in maps would be greatly appreciated expressions
