---
title: "A positive / success version of UserFacingError in FoOs"
source_url: "https://community.palantir.com/t/3923"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "84cb5d9ce9276ee140f069f7e54b5accda1265d90e566a58cda76cb2256c0865"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# A positive / success version of UserFacingError in FoOs

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-19T19:55:20.704Z updated=2025-05-19T19:55:20.704Z -->

Hey,

Is there an equivalent for UserFacingError but for *positive* things?

e.g UserFacingSuccess?I’d like to be able to say from a function, “Operation succeeded”

I know Actions can support custom success messages, but that’s a static thing and doesn’t allow for variables/dynamic messages.

The downside I can see here is that if the SuccessMessage is not a terminal call (i.e. doesn’t end the function execution), it could lead to a pop-up chain that’s quite bad in terms of UX.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-19T22:09:14.265Z updated=2025-05-19T22:09:14.265Z -->

Unfortunately there is no way at the moment to return any data from an ontology edit function. This is because the return type under-the-hood is a list of proposed edits.
