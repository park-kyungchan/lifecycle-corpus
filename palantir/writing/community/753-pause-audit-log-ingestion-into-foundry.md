---
title: "Pause audit log ingestion into Foundry"
source_url: "https://community.palantir.com/t/753"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "eb9faa9a2fb13ead1a1c8342e449eec34ca32f38246e93c82f9639e5aada669c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pause audit log ingestion into Foundry

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-17T16:35:31.281Z updated=2024-07-17T16:35:57.798Z -->

How do I pause audit log ingestion into Foundry? I tried pausing the associated schedule but that didn’t seem to have any effect.

I used [these instructions](https://www.palantir.com/docs/foundry/security/audit-logs-overview/) to create the audit log dataset, but now no longer need to ingest these files, so hoping to pause ingestion to same on compute usage.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-23T17:50:18.553Z updated=2024-07-23T17:50:18.553Z -->

Hi @user , there is currently no way to pause builds of an audit-export dataset in Foundry without deleting the dataset. However, if you delete the dataset, you will be able to re-create it if needed from the Control Panel UI following the same steps as before.

I’ve filed an FR internally to track this request, so we’ll update here if anything changes.
