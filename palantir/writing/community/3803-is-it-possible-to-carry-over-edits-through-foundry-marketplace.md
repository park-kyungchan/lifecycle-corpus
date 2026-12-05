---
title: "Is it possible to carry over edits through Foundry Marketplace?"
source_url: "https://community.palantir.com/t/3803"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "aacded7e61d32061ce0992bf61c926f87fe79066b830becc88793ec4b2a0a399"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Is it possible to carry over edits through Foundry Marketplace?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-07T09:50:18.602Z updated=2025-05-07T09:50:18.602Z -->

I have a Marketplace product containing edits applied through user actions and would like to lift-and-shift the entire product, including said edits, via Marketplace. Is this supported?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-05-19T08:57:08.451Z updated=2025-05-19T08:57:08.451Z -->

Thank you for your comments, [user] and [user]! After confirming with the Marketplace team that there is no built-in feature to support this, we ended up taking a very similar route. We created a “difference dataset” for each materialization dataset, containing only the rows that either differed from or did not appear in the backing dataset at migration time T0. We then merged those “difference datasets” into pipelines just ahead of the datasets that back object types in our new installation. This merge was done so that rows from the “difference dataset” always win.

Besides the limitations described by [user] and [user], this blocks upstream changes on any object that appears in the “difference dataset”, preventing pipelines from updating rows that users had previously edited (more details below, if useful). That trade-off was acceptable for us because our pipelines do not update historical rows and our system does not have object types that depend on materializations of other object types. A more complex transform could reproduce [two conflict-resolution modes](https://community.palantir.com/t/introducing-conflict-resolution-strategies-for-ontology-user-edits-and-datasource-updates-ga/346), but this was not needed in our case.

Details on possible updates to new installation’s object_type_a:

- 

Case 1: pipeline_1 updates a row present in frozen_materialization_a: the frozen row wins and the update is discarded. This will disable the Apply Most Recent conflict-resolution mode and is the accepted limitation of our approach.

  - Related sub-case: at T0 a row exists only in frozen_materialization_a and later re‑appears from the pipeline: this will not happen in our application but we added logic to our merging pipeline to monitor for this.

- 

Case 2: pipeline_1 updates a row not present in frozen_materialization_a: the update propagates normally and whichever conflict‑resolution mode is configured on object_type_a decides the winner. This is the desired behaviour for us.

- 

Case 3: User edits an object instance that maps to a row in frozen_materialization_a: user edit wins regardless of conflict-resolution mode because it happened after any row in frozen_materialization_a. This is the desired behaviour for us.

- 

Case 4: User edits an object instance that does not map to a row in frozen_materialization_a: whichever conflict‑resolution mode is configured on object_type_a decides the winner. This is the desired behaviour for us.

Our system does not use object types that rely on materializations of other object types (object_type_y on the attached diagram), but similar analysis should be performed for such cases. Cases 1 and 2 are especially important as updates can originate from pipelines (dataset_x → dataset_y) as well as from Ontology Actions on object_type_a (live_materialization_a → dataset_y).

[![new-installation](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8928038fe29c030057a7afb0c5312da13d585386_2_690x167.png)new-installation4916×1192 238 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8928038fe29c030057a7afb0c5312da13d585386.png)

[![current-installation](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/ff4c53d3bf9de88616e50ebe4a2d7b3c8d36f214_2_690x185.png)current-installation4412×1188 196 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/ff4c53d3bf9de88616e50ebe4a2d7b3c8d36f214.png)
