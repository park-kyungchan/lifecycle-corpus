---
title: "Font Awesome Ontology Icons"
source_url: "https://community.palantir.com/t/2980"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1dc7b47baeb45b1667daa87048daaa04299fd6109a0435245369d64d24515f03"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Font Awesome Ontology Icons

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-25T14:18:33.803Z updated=2025-02-25T14:18:33.803Z -->

Hi there! I would like to use icons from font awesome in addition to the ontology icons. Is this possible? (https://fontawesome.com/)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-27T19:54:44.343Z updated=2025-02-27T19:54:44.343Z -->

In most cases, no.

If you would like to set the icon for individual objects (not object types) you can use one of the following typeclasses (`hubble:media_url`, `hubble:icon`  or `hubble:thumbnail`) on an object property that contains a link to the icon or image you would like to use as a thumbnail. You can then point to fontawesome icons hosted externally or within foundry.

(for example, https://www.palantir.com/docs/foundry/workshop/widgets-object-table/#configuration-options)

Hope this helps
