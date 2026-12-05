---
title: "Automate: monitor dynamic object set returned by a function on objects"
source_url: "https://community.palantir.com/t/453"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fd29f0d81a35806192e1547cea658349cef986621c32a5c9a358acf203d5deda"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Automate: monitor dynamic object set returned by a function on objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-18T14:01:00.907Z updated=2024-06-18T14:04:17.691Z -->

Hi Community, I want to monitor edits to an object set that is slightly complex:

- start with an object type

- filter to a property

- get linked objects → those are the ones I want to monitor

This would be quite straightforward to get as a result of a function objects, but ofc. if I can also do the searcharound in the Automate UI that would be sufficient. Is there any way to achieve this?

Thanks,

Clemens

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-18T15:13:53.625Z updated=2024-06-18T15:13:53.625Z -->

Thanks, this works! Unfortunately now I can no longer do live monitoring, because having two object types and a join are not supported it seems. Maybe I need to re-design my ontology to make this work, or make a compromise on update latency.
