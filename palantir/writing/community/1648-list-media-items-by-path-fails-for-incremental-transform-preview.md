---
title: "`list_media_items_by_path` fails for incremental transform preview"
source_url: "https://community.palantir.com/t/1648"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3af1654352b326d67a7505371eb2bd6be4a02be43f2ca725a74af4be7db4bf3c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# `list_media_items_by_path` fails for incremental transform preview

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-25T19:32:24.949Z updated=2024-10-25T19:32:24.949Z -->

" A `PreviewIncrementalTransformInput` object does not have an attribute `list_media_items_by_path`. Please check the spelling and/or the datatype of the object."

Error while attempting to preview a transformation of a media set. The line of code that’s failing looks like

```
df = media_set_input.list_media_items_by_path(ctx)

```

My code is just like the [media sets examples](https://www.palantir.com/docs/foundry/transforms-python/media-sets/) except it’s an incremental transform.

Does previewing incremental transforms on media sets just not work?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-25T20:45:23.229Z updated=2024-10-25T20:45:23.229Z -->

Currently previewing incremental transforms on media sets is not supported
