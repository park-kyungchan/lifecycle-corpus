---
title: "Creating edit-only object in ontology manager"
source_url: "https://community.palantir.com/t/213"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d403b0ee8545455fe026770ad275f5b45d7154e9ac7dd7b430a974dcf3d8dea3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Creating edit-only object in ontology manager

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-09T19:29:51.147Z updated=2024-05-09T19:29:51.147Z -->

Is there a way to create an entirely edit-only object in OMA? I can set it up to be created (providing a backing dataset to be used for permissions but not using any columns from it) but it throws an error when saving about having an edit-only primary key property. I know I can just create an empty dataset with the schema I want but I was hoping with the option of edit-only properties that I’d be able to create an object without needing an empty schema dataset now. Wondering if there is another way around this.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-13T14:13:50.751Z updated=2024-05-14T07:31:12.469Z -->

There’s currently not a way to achieve this. (The main reason for this, is that the dataset is needed for permissioning reason). There’s ongoing work to make this flow easier (By autogenerating a backing dataset for you in in the ontology manager) to make this flow easier!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-24T12:04:39.710Z updated=2024-09-24T12:04:39.710Z -->

Hi @user , coming back to @user 's note here the flow of create edit-only object type has been improved. Ontology Manager app will now create and manage the backing datasource on your behalf for edit-only object types.

[![Screenshot 2024-09-24 at 14.03.48](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5977e5293ac746ff2aa645a6aa2540d9407a4cb7_2_683x499.png)Screenshot 2024-09-24 at 14.03.481608×1176 65 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5977e5293ac746ff2aa645a6aa2540d9407a4cb7.png)
