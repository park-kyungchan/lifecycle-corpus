---
title: "Add an \"exported\" flag to an Object Type"
source_url: "https://community.palantir.com/t/4366"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7adf80f03dc8b65efbdedc89bf4438e8ce7d65869b4dadc180fa72eb153b6935"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Add an "exported" flag to an Object Type

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-02T07:34:14.461Z updated=2025-07-02T07:34:59.831Z -->

I would like to export object, so I’m using a materialized dataset and an External Transform. This produces a “exported” dataset, with the primary key of the objects that were processed and exported.

I would like to bring back this information into my original object. How can I do so ?

Using MDO (Multi-datasource backed object, see https://www.palantir.com/docs/foundry/object-permissioning/multi-datasource-objects) would produce a cycle, to what I see, which is not authorized by Foundry. What would be the closest/simplest solution ?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e99238a890ea3a34b22b36102ab89d98ec8a8ccf_2_690x229.png)image2018×670 116 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e99238a890ea3a34b22b36102ab89d98ec8a8ccf.png)
