---
title: "Can Data expectations be set to WARN instead of FAIL?"
source_url: "https://community.palantir.com/t/904"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b5821c56d6e09219c0e1da5a58d759a8711a4f4aea699e21dc91a9ed91d91c73"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can Data expectations be set to WARN instead of FAIL?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-02T01:15:59.288Z updated=2024-08-02T01:19:51.860Z -->

Some values in a column I have can be NULL for various business reasons. Is there a way for me to set data expectations so that they only WARN when NULLs are detected, instead of failing the entire expectation?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-02T05:35:21.642Z updated=2024-08-02T05:35:21.642Z -->

As mentioned in the getting started on data expectations part of our documentation (https://www.palantir.com/docs/foundry/transforms-python/data-expectations-getting-started/#create-checks), the check can be set to WARN or FAIL when the error occurs like so

```
Check(expectation, 'Check unique name', on_error='WARN/FAIL')

```
