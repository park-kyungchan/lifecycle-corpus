---
title: "Ontology: User Edit Conflict Resolution in Materialization Dataset"
source_url: "https://community.palantir.com/t/406"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f685ad8d32602c8b5f5f662c22c10d5472fab2e88e39cfd717bf697eadb83f26"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Ontology: User Edit Conflict Resolution in Materialization Dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-10T18:31:23.417Z updated=2024-06-10T18:31:23.417Z -->

Hi all – I currently plan to use " Apply most recent value" strategy to resolve conflicts between user edits and datasource updates (see: https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#strategy-2-apply-most-recent-value). I’ll need to have a materialization for this object to use in other pipelines. Can I assume that the materialized dataset (https://www.palantir.com/docs/foundry/object-edits/materializations/) also reflects my choice of the “Apply most recent value” strategy? i.e., I want the materialization to have the value from the latest datasource update, if it came after the latest user edit – and not simply just have the latest user edits.

I assume that the materialization should reflect “Apply most recent value” strategy because a materialization is, after all, “data contained in objects of this type into datasets” – but want to confirm before proceeding. Thanks

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-10T19:01:39.377Z updated=2024-06-10T19:01:39.377Z -->

Hi @user ,

Yes Object Storage V2 will respect the “Apply most recent value” value also. in its [materializations](https://www.palantir.com/docs/foundry/object-edits/materializations/).

We will update the documentation to clarify your question.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-10T19:10:58.418Z updated=2024-06-10T19:10:58.418Z -->

Thank you @user
