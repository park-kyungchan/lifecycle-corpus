---
title: "How can I validate that my user has the permission to execute an Action?"
source_url: "https://community.palantir.com/t/1805"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9ae5ca6f99506f22f10e50b54b5ad5ba4ec70edae5a6dbb1587954c4fcba9be6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I validate that my user has the permission to execute an Action?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-08T09:05:28.756Z updated=2024-11-08T09:05:28.756Z -->

I’m building an application and I want to validate that my users can execute the Actions that are part of my Ontology.

I know there is an “access checker” on Objects, and resources in general, but is there something equivalent for Actions ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-08T09:49:26.833Z updated=2024-11-08T09:49:26.833Z -->

If you’re using this action type in a Workshop module, you can use the `Check access` functionality in Compass.

This will check whether the user has permission to see the action type, and whether they will satisfy any user attribute submission criteria.

[![Screenshot 2024-11-08 at 10.48.37](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d6eee98a287b507bbb1172f65e7d75ee69c67071_2_267x500.png)Screenshot 2024-11-08 at 10.48.37369×691 29 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d6eee98a287b507bbb1172f65e7d75ee69c67071.png)

[Also see the documentation here](https://www.palantir.com/docs/foundry/security/checking-permissions/)
