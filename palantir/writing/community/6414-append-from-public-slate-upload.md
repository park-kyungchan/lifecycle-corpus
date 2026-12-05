---
title: "Append from Public slate upload?"
source_url: "https://community.palantir.com/t/6414"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-04-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cf14d7b86a8a89ce78ad69b4728cedd7c6a9fb48c5b8a2a32fce5f66623fdac9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Append from Public slate upload?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-04-15T17:12:28.355Z updated=2026-04-15T17:14:27.497Z -->

How can I append data in a dataset from a Public slate ? How and what should be configured so that the buffer dataset doesn’t get “snapshots” ?

https://www.palantir.com/docs/foundry/slate/public-applications-data-upload

Alternatively, is it possible to directly upload in a mediaset ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-04-15T17:35:27.519Z updated=2026-04-15T17:35:27.519Z -->

The Secure Upload functionality only supports what is specified in the [linked docs](https://www.palantir.com/docs/foundry/slate/public-applications-data-upload). Slate queries only support JSON via HttpJSON datasources.
