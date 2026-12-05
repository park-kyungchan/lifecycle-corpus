---
title: "MDO: Does deleting/renaming a column of one dataset cause indexing of entire object to fail"
source_url: "https://community.palantir.com/t/5593"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c0fa86325f8ecc4e74e94a0c98f0771c22dc600a05627f42a3fc978a5c6e3c7a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# MDO: Does deleting/renaming a column of one dataset cause indexing of entire object to fail

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-12-03T17:11:12.438Z updated=2025-12-03T17:11:12.438Z -->

Thinking through an MDO where different user groups each own a different input dataset. If one of them renames a property-backing column or messes up a primary key, does that block indexing for the entire MDO, or just the columns that are backed by the broken input dataset?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-12-04T14:19:11.158Z updated=2025-12-04T14:19:11.158Z -->

Answering my own question after testing: MDOs are a lot more robust than this. Failures are localized to just updates to the input dataset that’s failing, not the entire object.

In the screenshot below, `Test dataset 2` is broken because of a schema change. This makes updates *not occur at all*– it doesn’t update any properties until the error is fixed.

`Test dataset 1` and the properties backed by its columns is unaffected by this, updates will propagate to objects as usual.

All of this is true for duplicate PK errors as well as schema errors.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5b26ce3ff3c3b7c9390e402fedebf4ba18fa0c24_2_690x113.png)image1034×170 15.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5b26ce3ff3c3b7c9390e402fedebf4ba18fa0c24.png)
