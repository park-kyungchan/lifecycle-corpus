---
title: "How can I display an image from a media set in my OSDK app?"
source_url: "https://community.palantir.com/t/5298"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6e683c46d274c27784010e96398d24dea35b53fa1e672ba051f03426c46302bf"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I display an image from a media set in my OSDK app?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-21T13:21:55.246Z updated=2025-10-21T13:21:55.246Z -->

I can access the media set information on a property of an object:

```

{“mimeType”:“image/png”,“reference”:{“mediaSetViewItem”:{“mediaSetRid”:“ri.mio.main.media-set.00000000-0000-0000-0000-000000000000”,“mediaSetViewRid”:“ri.mio.main.view.00000000-0000-0000-0000-000000000000”,“mediaItemRid”:“ri.mio.main.media-item.00000000-0000-0000-0000-000000000000”},“type”:“mediaSetViewItem”}}

```

Is there easy way to construct a URL so that the browser could display an image that doesn’t involve me downloading the image first?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-21T20:20:30.920Z updated=2025-10-21T20:20:56.138Z -->

Hi, I believe you can hit the [read media content endpoint](https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/read-media-content/) and use the content stream from that to render the image. Exact steps would depend on what your front-end is built with.
