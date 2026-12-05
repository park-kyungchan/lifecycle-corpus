---
title: "Create Object and Link in Automate"
source_url: "https://community.palantir.com/t/860"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7015c32d675d70d5ed2a17ae82b2b2704286a2b568c9817d59dcdee25d76db9b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Create Object and Link in Automate

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-29T10:33:30.021Z updated=2024-07-29T10:33:30.021Z -->

What is the correct configuration, in Automate, to trigger the creation of a new object and a link between the new object and the object that has triggered.

I have an action that creates a new object and generates the link, however in Automate I only see the parameter for the triggered object, and not the object created as part of the action.

Thanks

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-29T11:36:54.394Z updated=2024-07-29T11:36:54.394Z -->

FYI, the required link type is a many to many

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-29T13:21:52.173Z updated=2024-07-29T13:22:10.664Z -->

For reference, this is solved. In the action, the primary key needs to be at the top of the parameter list when adding a new link. On selecting “Add link” Foundry will take the parameter, change it from UUID to string, but add a new typeclass of generate uuid for this parameter. This then sets up the action correctly to be called by automate
