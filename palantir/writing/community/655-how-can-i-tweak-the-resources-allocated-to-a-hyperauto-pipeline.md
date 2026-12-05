---
title: "How can I tweak the resources allocated to a HyperAuto Pipeline?"
source_url: "https://community.palantir.com/t/655"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ae5f27d5707367ebabfc6c2f964734a4cc4d6a6888134258ac671576dc2bb79c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I tweak the resources allocated to a HyperAuto Pipeline?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-09T07:50:09.995Z updated=2024-07-09T07:54:41.681Z -->

I’m using HyperAuto to ingest data from SAP.

Once the pipeline is setup, it is slower than what I expect. How can I attribute more resources to this pipeline so that it runs faster ?

Are there other tweaks (incremental ?) so that the pipeline can run faster ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-16T12:33:16.270Z updated=2024-07-16T12:33:16.270Z -->

You are able to adjust the build settings of the HyperAuto pipeline in the same way you would normally for any Pipeline Builder pipeline. E.g. the drop-down shown here: https://www.palantir.com/docs/foundry/pipeline-builder/management-native-acceleration/#build-settings
