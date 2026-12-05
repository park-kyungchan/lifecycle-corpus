---
title: "How can I serialize a filter variable to a string in Workshop?"
source_url: "https://community.palantir.com/t/192"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e693f0235c4fde34b7406623cd57bf1f23f74b6998e04fb57959d68d1f258a70"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# How can I serialize a filter variable to a string in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-02T18:19:53.705Z updated=2024-05-02T18:19:53.705Z -->

I want to serialize and unserialize a string to a filter variable in Workshop, for instance to pass it to a function, an action or to store it/retrieve it later.

How can I cast a filter variable to a string to do the above ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-02T18:34:44.726Z updated=2024-05-02T18:34:44.726Z -->

This isn’t currently supported

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-02T20:13:01.075Z updated=2024-05-02T20:13:01.075Z -->

You may be able to set up an object set filter variable in a way where it references strings, instead of serializing/deserializing the object set filter itself. This is hinted at in the [Workshop routing docs](https://www.palantir.com/docs/foundry/workshop/routing/#unsupported-variables-types-in-the-url) where storing an object set filter variable in the URL is similarly not supported.
