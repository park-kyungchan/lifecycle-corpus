---
title: "Backfilling a property after changes to streaming pipeline"
source_url: "https://community.palantir.com/t/5253"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8ddee46b2f978739eb446737c9686b3cb0eac05ae3fd946be7539e88fc9ade17"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Backfilling a property after changes to streaming pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-15T14:39:03.597Z updated=2025-10-15T14:39:03.597Z -->

Hi! I have a streaming pipeline populating my backing data source for an object type. I would like to add a new property ‘Intelligence_Discipline’ that will always be set to ‘Intelligence Fusion’. I was going to add an expression to my transform in the pipeline to set the column in the data source always to '‘Intelligence Fusion’.

My question, because this is a streaming pipeline, it won’t backfill all the objects in the object type correct? And if so, in addition to adjusting the transform in the streaming pipeline, what is the best way to backfill all the objects with this new property? As per my understanding, all the objects would have ‘Intelligence_Discipline’ but they existing ones would be set to null?
