---
title: "How do I convert Pipeline Builder object types to generic object types?"
source_url: "https://community.palantir.com/t/865"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3be5e36fb12c04dd9549ec953954b71e09eecfd10c1faa93e40a8ba110333c32"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# How do I convert Pipeline Builder object types to generic object types?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-29T16:53:48.294Z updated=2024-07-29T16:53:48.294Z -->

Hello!

Currently Object Types defined using Pipeline Builder are restricted in the Ontology Editor application, such that all edits must occur within the Builder app and some features are unavailable as a result.

How can I unlock these object types / migrate them somehow to be editable in the main application?

Thanks folks ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

Steve

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-29T17:00:56.295Z updated=2024-07-29T17:00:56.295Z -->

Hey Steve! We actually just GA-ed a bunch of Pipeline Builder <> ontology improvements, one of which will allow you to allow edits in pipeline builder and OMA (see screenshot where you can toggle the allow edits in PB)

If it’s not on your stack yet, and you need it ASAP, you can also disown the object (second screenshot)

[![Screenshot 2024-07-29 at 12.59.29 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/2f794ad86f60e26535e407f86e95ee44e4a04339_2_690x479.png)Screenshot 2024-07-29 at 12.59.29 PM1174×816 55.2 KB](https://canada1.discourse-cdn.com/palantir/original/1X/2f794ad86f60e26535e407f86e95ee44e4a04339.png)

[![Screenshot 2024-07-29 at 12.59.52 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/97cba6a6e946c10cd73f474e2ab73baa326eca95_2_690x329.png)Screenshot 2024-07-29 at 12.59.52 PM1082×516 33 KB](https://canada1.discourse-cdn.com/palantir/original/1X/97cba6a6e946c10cd73f474e2ab73baa326eca95.png)

We’ll be updating the docs this week to include all of the latest features so keep an eye out!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-10T17:54:09.831Z updated=2025-04-10T17:54:58.298Z -->

“Allow edits to objects of this type” is the equivalent to this Allow edits toggle in the Ontology Manager.

Ontology Manager:

[![Screenshot 2025-04-10 at 1.53.40 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7b364bbe728ba9ce065d930379288df9c41f5261_2_690x105.png)Screenshot 2025-04-10 at 1.53.40 PM1203×184 16.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7b364bbe728ba9ce065d930379288df9c41f5261.png)

Pipeline Builder:

[![Screenshot 2025-04-10 at 1.54.32 PM](https://canada1.discourse-cdn.com/palantir/original/2X/7/7fe8d4c64aa0d609874f4240aad4a6becf3fa231.png)Screenshot 2025-04-10 at 1.54.32 PM299×211 6.51 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7fe8d4c64aa0d609874f4240aad4a6becf3fa231.png)

It won’t allow the addition of edit-only properties right now

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-04-14T13:28:20.065Z updated=2025-04-14T13:28:20.065Z -->

Yes and we currently are not tracking a specific deprecation end date to that feature so you can expect this functionality to remain in the tool for the time being
