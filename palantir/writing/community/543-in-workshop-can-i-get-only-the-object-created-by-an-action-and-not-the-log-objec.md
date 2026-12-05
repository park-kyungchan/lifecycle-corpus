---
title: "In Workshop, can I get only the object created by an Action and not the log Object?"
source_url: "https://community.palantir.com/t/543"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7dead69fb6cce593cf5fc5b00c7e57b010162e202b60dfda59b8adbe6ce4703a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# In Workshop, can I get only the object created by an Action and not the log Object?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-27T07:57:32.761Z updated=2024-06-27T07:57:32.761Z -->

In Workshop, I trigger an Action that creates one Object Instance, and this also creates one Log object instance.

As there is an option in Workshop to populate an object set with what the action created, I get an object set with the two above objects instances, so mixing up 2 objects types.

I only want to have an object set with the “real” object that was created and not the log object - How can I get it ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-27T07:58:40.439Z updated=2024-06-27T07:58:40.439Z -->

One solution I can see is to filter this “mixed” object set to only the object type you want.

A way to do that is to perform an intersection with the set of all objects instance of the object type you want.

Note: You might need to setup auto-refresh so that the new objects are getting populated as well (are included in the other side of the set).
