---
title: "Is there a limit to the number of resources that can be edited on a Foundry Branch?"
source_url: "https://community.palantir.com/t/2784"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8f2032ddb11510cddee6b21f44e254bdbcd2b8c8eb65bfa914da15d510d9c4dd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there a limit to the number of resources that can be edited on a Foundry Branch?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-04T19:02:41.832Z updated=2025-02-04T19:02:41.832Z -->

Is there a limit to the number of resources that can be edited to a Foundry Branch?

I am cleaning up our ontology and want to confirm if there are concerns with modifying a large number of object types and actions on a single branch.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-04T19:10:06.861Z updated=2025-02-04T19:10:06.861Z -->

Theoretically no! The UI is not paginated at the moment however and will only show 100 “resources”. This is fine since in almost every case all changes to a single ontology are considered a single “resource”.

The one thing to consider here is that even if the changes are simple, the more that you add → the more complex that the review process can be. Specifically finding the subset of users required to approve all changes across all resources.

Main takeaways are:

1. There is no limit

2. As you add more though, consider if you can do the work in smaller chunks because complexity can grow for the review and merge process as you go.
