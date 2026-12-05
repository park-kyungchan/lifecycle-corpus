---
title: "Replace Backing Dataset of Object Created In Pipeline Builder"
source_url: "https://community.palantir.com/t/1746"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "16debf6cdffa202647c0b6fd0b27b6bb86f761dbf92e0efc1d3407760c2f9021"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Replace Backing Dataset of Object Created In Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-04T17:20:24.729Z updated=2024-11-04T17:20:24.729Z -->

Hi - how do I replace the backing dataset for an object that was initially created via PB but then deleted from the PB pipeline? The “Replace Dataset” button in OMA is greyed out for this object, and the object output itself is no longer contained within the original pipeline. Can one  disown the pipeline on the object / replace the backing dataset? Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-04T17:50:58.227Z updated=2024-11-04T17:50:58.227Z -->

Hey! Check out my reply here: https://community.palantir.com/t/how-do-i-convert-pipeline-builder-object-types-to-generic-object-types/865

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-04T18:17:01.751Z updated=2024-11-04T18:17:01.751Z -->

Thank you! How do I go about this if the pipeline output is no longer part of the pipeline?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-04T18:24:54.370Z updated=2024-11-04T18:24:54.370Z -->

you can bring it back by creating a new object, giving it the same ID as the object, and then disowning it. out of curiosity, why do you need to disown here?
