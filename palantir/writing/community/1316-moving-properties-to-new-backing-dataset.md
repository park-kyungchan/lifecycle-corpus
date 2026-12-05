---
title: "Moving properties to new backing dataset"
source_url: "https://community.palantir.com/t/1316"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7646a223d521cbbe2d208149ee46f97095f744b38f12eea7475402c0b65a7861"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Moving properties to new backing dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-19T10:11:01.269Z updated=2024-09-19T10:11:01.269Z -->

I want to move a few properties to a new backing dataset, but I don’t want to lose edits on those properties, is this possible?

I.e.

I had backing dataset A, which i’m splitting into backing dataset A and B. I want the properties and edits in OMA from this change to remain identical, is this possible?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-19T10:14:13.950Z updated=2024-09-19T10:14:13.950Z -->

If it’s OSv2 (and I assume it is, because you are planning to use two datasources), you can leverage [schema migrations](https://www.palantir.com/docs/foundry/object-edits/schema-migrations/#list-of-supported-schema-migrations-in-osv2) to move edits when switching a property from one datasource to another.

- **Move edits:** This migration instruction moves all existing user edits on a specific property or on the entire object type. This instruction is generally used in two cases:

  - When an existing property is renamed or deleted and being replaced by a new property, or

  - **When the input datasource of an object type is being replaced by another datasource.**

https://www.palantir.com/docs/foundry/object-edits/schema-migrations/#list-of-supported-schema-migrations-in-osv2

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-19T10:49:44.377Z updated=2024-09-19T10:49:44.377Z -->

One thing to note here with respect to `Move edits` migration, is that it’s not relevant when you’re still keeping `Datasource A` around here. In that case you can freely change the backing datasource of the properties to a new datasource you’re adding, without loosing edits.

However, if `Datasource B` doesn’t constain a primary key for the same values as `Datasource A` had, your property edits will no longer be visible once the indexing has finished. It’s only if `Datasource B` also has an entry for that primary key that edits will still be visible
