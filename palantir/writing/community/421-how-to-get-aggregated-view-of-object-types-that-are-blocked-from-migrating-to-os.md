---
title: "How to get aggregated view of object types that are blocked from migrating to OSv2?"
source_url: "https://community.palantir.com/t/421"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c49c6d96a2e2e95b5c1b3f50ae3e74db25ff7f75929e298a8b219db70306d7b9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to get aggregated view of object types that are blocked from migrating to OSv2?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-12T13:55:15.288Z updated=2024-06-13T11:07:28.827Z -->

We are migrating our objects to OSv2, and want to get an overview of the work that needs to be done. Is there any simplre way of achieving this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-13T11:08:53.462Z updated=2024-06-13T11:10:12.731Z -->

Hey! It’s possible to get that information using Ontology Manager.

First, you can filter your object types or link types to “Object Storage V1” storage backend:

[![Screenshot 2024-06-13 at 12.06.37 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/b40de3499ab7b6fe2638bc7eebdb7ea60f5e9178_2_321x500.png)Screenshot 2024-06-13 at 12.06.37 PM750×1168 54 KB](https://canada1.discourse-cdn.com/palantir/original/1X/b40de3499ab7b6fe2638bc7eebdb7ea60f5e9178.png)

The you can bulk select them and open the bulk Object Storage V2 migration assistant:

[![Screenshot 2024-06-13 at 12.02.37 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/576cb1e1eb7f31dea0061b0e928c421866664aa8_2_690x132.png)Screenshot 2024-06-13 at 12.02.37 PM2114×406 42.5 KB](https://canada1.discourse-cdn.com/palantir/original/1X/576cb1e1eb7f31dea0061b0e928c421866664aa8.png)

If any of the object types are blocked from migrating, you will see a list of them:

[![Screenshot 2024-06-13 at 12.02.22 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/e32e95ed3afe40ec858c6ac96e3c835db642f626_2_690x307.png)Screenshot 2024-06-13 at 12.02.22 PM1028×458 28.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/e32e95ed3afe40ec858c6ac96e3c835db642f626.png)
