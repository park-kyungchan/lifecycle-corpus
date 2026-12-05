---
title: "Custom value formatting for strings"
source_url: "https://community.palantir.com/t/3818"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4c0c39b821d68f82b84afe8301db462a51d0d46acd9984c176e2ccc53c6354f2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Custom value formatting for strings

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-08T19:48:21.000Z updated=2025-05-08T19:48:41.117Z -->

what’s the best way to provide a display name for a property? E.g. lets say some property has values that look like x.y.z but you only want to display z in an object table, while leaving the underlying value intact as x.y.z?

essentially value formatting but in a custom way

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-09T13:05:25.509Z updated=2025-05-09T13:05:25.509Z -->

ObjectTable supports function backed columns where you can apply a custom transformation to your data, however this affects the data in the table rather than just the display, so for example sort would run on the “z” part of “x.y.z” from your example
