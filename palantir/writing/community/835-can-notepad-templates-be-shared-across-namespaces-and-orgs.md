---
title: "Can Notepad templates be shared across Namespaces and Orgs?"
source_url: "https://community.palantir.com/t/835"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3556217eabb98ccfb02f40a7dc25df7c96d250812a6c5353b756af4c320ec5a8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Can Notepad templates be shared across Namespaces and Orgs?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-25T11:43:01.017Z updated=2024-07-25T11:43:01.017Z -->

Looking at Notepad template docs, it doesn’t specify to what realm a Notepad template is published. Is it Project, Namespace or are template access managed differently?

Thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-26T12:31:42.125Z updated=2024-07-26T12:31:42.125Z -->

Thanks Julio! What alternative do you propose for my requirements.

I have a global ontology. That gets pushed to other Namespaces with Restricted Views. I also need to share the same dashboards, on the same ontology, in each Namespaces. Thanks

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-08-05T18:02:03.194Z updated=2024-08-05T18:02:03.194Z -->

> The namespace would need to be accessible by all your organizations that need to make use of the template. Visibility and access rules would still need to be applied accordingly to the groups. You will also have to recreate the template in that namespace.

Thanks! That’s what we’ll go for. Either that or a single Workshop app using restricted views.
