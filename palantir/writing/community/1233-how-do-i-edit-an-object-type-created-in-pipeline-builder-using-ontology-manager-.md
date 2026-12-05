---
title: "How do I edit an object type created in Pipeline builder using Ontology Manager when it has been removed from the pipeline"
source_url: "https://community.palantir.com/t/1233"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ddeb7beea7c9f1fbcb7554956c981497ba132da0a383d3fd7c06aedb43b68410"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I edit an object type created in Pipeline builder using Ontology Manager when it has been removed from the pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-06T18:55:23.412Z updated=2024-09-06T18:56:50.645Z -->

Hello!

I have an object type that was created with Pipeline builder. I removed the object type from the pipeline builder and replaced it with an output dataset. How can I change the backing dataset of this object type? In ontology manager, I’m not allowed to change the backing dataset. The object type is no longer present in the Pipeline builder pipeline so I can’t use the built-in [“Disown type”](https://community.palantir.com/t/how-do-i-convert-pipeline-builder-object-types-to-generic-object-types/865/2).

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-07T00:20:03.379Z updated=2024-09-07T00:21:25.078Z -->

To resolve this, you have to revert the Main branch to a previous version containing the object type. You can then “Disown type”. Following this, you can revert the Main branch to the latest correct version and deploy.
