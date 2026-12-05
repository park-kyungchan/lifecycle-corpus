---
title: "Python Functions User Facing Error"
source_url: "https://community.palantir.com/t/2120"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f5f697430827f6f7623be4a342926af7edf4770f64a1f8841f2cd8514a007b02"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Python Functions User Facing Error

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-06T16:02:21.211Z updated=2024-12-06T16:02:21.211Z -->

Is there a python function equivalent of [typescript User Facing Errors](https://www.palantir.com/docs/foundry/functions/user-facing-error/)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-06T16:18:16.394Z updated=2024-12-06T16:18:16.394Z -->

Yes! You can use `UserFacingError` from the `functions.api` package:

```
from functions.api import UserFacingError

...

raise UserFacingError("User-facing error message")

```

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-12-06T16:30:12.443Z updated=2024-12-06T16:30:12.443Z -->

Thank you! Is this called out in the public docs? I tried to look there but could not find it.
