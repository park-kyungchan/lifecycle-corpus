---
title: "API to get writeback / materialized dataset of Object Type"
source_url: "https://community.palantir.com/t/2194"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83a3de2e165f8ad5ab87bdf0f8f4f401bf9e87cd66a0f2d0b42038e5eb5248e5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# API to get writeback / materialized dataset of Object Type

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-12T13:57:38.081Z updated=2024-12-12T13:57:38.081Z -->

Hello,

What is the API I can use to get the writeback or materialized dataset RID of an Object Type?

The official [Get Object Type](https://www.palantir.com/docs/foundry/api/ontologies-v2-resources/object-types/get-object-type#get-object-type) endpoint unfortunately doesn’t return that. Reverse engineering the front-end I see endpoint `/objects-writeback/api/writeback/getDatasetsForObjectType/{object_type_rid}`, but I’m not sure if that’s the best one?

Thank you,

Lukas

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-12T17:25:48.767Z updated=2024-12-12T17:25:48.767Z -->

`/objects-writeback/api/writeback/getDatasetsForObjectType/{object_type_rid}` is the correct endpoint to use. Unfortunately, I don’t think we have a documented API in https://www.palantir.com/docs/foundry/api for this yet.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-13T08:32:30.573Z updated=2024-12-13T08:32:30.573Z -->

Thank you Simon.

For reference I’m adding here that it’s request POST `/objects-writeback/api/writeback/getDatasetsForObjectType/{object_type_rid}` with payload `{pageSize: int}`

There is also batch version with POST `/objects-writeback/api/writeback/batchGetDatasetsForObjectType` with payload `{objectTypes: [objectTypeRids], pageSize: int}`
