---
title: "Object set: Failed to execute query with an error: ObjectSet:EntityTypesNotInitialized"
source_url: "https://community.palantir.com/t/1202"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "581451ca7f072ca55f0d1f67d0a3906986d6bebb435802cf57feee03edb0b894"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Object set: Failed to execute query with an error: ObjectSet:EntityTypesNotInitialized

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-03T13:43:18.696Z updated=2024-09-03T13:48:53.859Z -->

I have a set of objects from an object type that I have just created.

When I try to query them, or perform an action in an application like vertex, i get an error `ObjectSet:EntityTypesNotInitialized`  - why is that? What can I do to fix this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-03T13:46:33.145Z updated=2024-09-03T13:46:33.145Z -->

Hi @user

`ObjectSet:EntityTypesNotInitialized` usually means that your object type has yet to have successfully indexed once. If you check out the object type in the Ontology Manager, you should be able to see in the overview page whether it’s still running it’s first index, and check out the `datasources` tab to see additional details.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-03T13:47:28.801Z updated=2024-09-03T13:51:13.131Z -->

You may be experiencing this problem if you data has not yet initialised to the ontology’s object storage.

The time it takes for the object type to initialise is proportional to the volume of data. You can check the status of the initialisation by looking in the ontology management app (`/workspace/ontology`), navigating to “datasources” and looking at the pipeline the ontology has created in the background. Once that pipeline is complete you can then query your object for the first time.

[![Screenshot 2024-09-03 at 15.44.21](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/587be16f2170aa49b530f469af40d7015ad8c359_2_690x408.png)Screenshot 2024-09-03 at 15.44.212384×1410 260 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/587be16f2170aa49b530f469af40d7015ad8c359.png)
