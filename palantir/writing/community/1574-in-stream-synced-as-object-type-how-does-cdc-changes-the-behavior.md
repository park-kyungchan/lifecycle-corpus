---
title: "In Stream synced as Object Type, how does CDC changes the behavior?"
source_url: "https://community.palantir.com/t/1574"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a289d80b550f1ae117727f6fd3c89266f14c16692ccd867df726dd1a384babac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# In Stream synced as Object Type, how does CDC changes the behavior?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-18T12:36:07.077Z updated=2024-10-18T12:36:07.077Z -->

Looking at this page of the docs: https://www.palantir.com/docs/foundry/data-integration/change-data-capture/

It seems that one can setup a sync in “CDC” mode, so that the archive view of the stream will be deduplicated and only show the “latest data for each key”, which behaves a bit like a deduplicating View.

However, isn’t that the behavior of the Ontology even without setting up CDC in the stream itself ?

If I plug a stream to back an Object Type, if new primary keys are received, updates will be seen to the existing objects, isn’t it ? How is the CDC setup on the stream changing this behavior ?

Also, does the CDC setting has any cost implication ?

Thanks,
