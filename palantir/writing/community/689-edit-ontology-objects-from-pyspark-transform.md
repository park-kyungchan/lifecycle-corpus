---
title: "Edit ontology objects from Pyspark transform"
source_url: "https://community.palantir.com/t/689"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "575ed1454efd95a88423f47eb88716cb7e0369d47ade64ee87a4259b288d5909"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Edit ontology objects from Pyspark transform

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-10T18:19:44.709Z updated=2024-07-10T18:19:44.709Z -->

Is it possible to create/edit/delete ontology objects from Pyspark transforms? If yes, then what would a dummy example transform look like?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-11T13:37:01.585Z updated=2024-07-11T13:37:01.585Z -->

Hi @user,

Outside of updating the backing dataset of an object type (which can lead to conflicts as soon as there are edits on the objects), the only way to safely interact with objects from pyspark transforms is via the [Actions API](https://www.palantir.com/docs/foundry/api/ontology-resources/actions/apply-action/) within an [external transform](https://www.palantir.com/docs/foundry/data-integration/external-transforms/).

Hope that helps.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-11T20:25:08.472Z updated=2024-07-11T20:26:26.734Z -->

If you’re looking for a smoother developer experience than trying to make Python Requests calls to the various ontology APIs directly, you could consider creating a [Developer Console application](https://www.palantir.com/docs/foundry/ontology-sdk/create-a-new-osdk/) that includes all the various objects types and action types that you may wish to interact with, generate a python OSDK package for it, then import and use the generated library in your python transform.
