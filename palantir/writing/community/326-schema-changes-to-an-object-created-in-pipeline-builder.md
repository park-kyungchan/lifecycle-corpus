---
title: "Schema Changes to an object created in Pipeline Builder"
source_url: "https://community.palantir.com/t/326"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dfb7fc5f73e072e960032f366a75bfbe1fb9ee351808468302f56b2e28b940a7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Schema Changes to an object created in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-03T20:09:00.498Z updated=2024-06-03T20:09:00.498Z -->

I have a snapshot pipeline that outputs an object and I am trying to change the data type of one of the properties directly from Pipeline Builder (I changed the data type both in the pipeline and in the metadata). The schema updates in pipeline builder and deploys without an error, but I get an error in OMA that the schema does not match the existing schema.

Is there a recommended way to edit the schema for ontology objects created in Pipeline Builder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-03T21:55:29.025Z updated=2024-06-03T21:55:29.025Z -->

Hey Sasha! We’re currently in the process of Beta testing an improved version of ontology <> pipeline builder where you will be able to change the data types in either platform without having to do it in both. Are you beta testing and running into this issue or is this with the regular ontology in pipeline builder integration?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-03T22:22:18.106Z updated=2024-06-03T22:22:18.106Z -->

Hey! Thanks for the reply. I am not beta testing, this is with the regular ontology in pipeline builder integration. I am actually blocked from making changes to the properties in OMA (so I cannot change it in 2 places).

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-04T14:21:16.637Z updated=2024-06-04T14:21:40.230Z -->

Hi Sasha, what is the exact error that you are seeing in OMA? Would you be able to share a screenshot?
