---
title: "How to temporary flush the content of an Object Type?"
source_url: "https://community.palantir.com/t/997"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5cf5a2ea9a0db14910fd8b8a526c55632d578573880707cf3d2844e72c4d8da7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How to temporary flush the content of an Object Type?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-12T07:02:59.818Z updated=2024-08-12T07:02:59.818Z -->

I have a test object which has numerous rows (>1M) and which [daily indexed storage cost](https://www.palantir.com/docs/foundry/resource-management/overview/).

I would like to temporarily “flush” this object so that no Object instance is indexed. I don’t want to delete the configuration of the object (e.g. I don’t want to fully delete the object).

Is it possible to just “deindex” the Object Type ? Or flush the content temporarily ?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-20T14:07:58.638Z updated=2025-01-20T14:07:58.638Z -->

You can  click ‘remove’ on the object backing which should keep the object type registered, but no instances indexed.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e5fe3e2ec43868f0c66ca30d4e984b9f7135c8d9_2_690x201.png)image892×260 23.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e5fe3e2ec43868f0c66ca30d4e984b9f7135c8d9.png)

I’m not sure what exactly this will break, but it might be less disruptive to just switch the backing dataset to an empty one as Yurri suggests.
