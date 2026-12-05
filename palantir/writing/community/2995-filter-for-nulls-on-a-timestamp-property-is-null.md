---
title: "Filter for nulls on a timestamp property is null"
source_url: "https://community.palantir.com/t/2995"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d61ad455d222022aab62bd51881fc0dff39611069161a655ce4312afbf5d7ab3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Filter for nulls on a timestamp property is null

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-25T23:40:10.206Z updated=2025-02-25T23:40:10.206Z -->

How do I check if a timestamp property is null in an Object Set filter?

e.g. I want to do something like:

let x = Objects.search().XYZ().filter(r => r.time=== undefined)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-26T02:22:54.196Z updated=2025-02-26T02:22:54.196Z -->

Have you tried using the “hasProperty()” method that’s mentioned in the docs?

> All property types support the `.exactMatch()` filter, which filters to objects with an exact match on that property value. This is useful to filter for exact matches on strings (as in the example above), or to filter on the primary key of an object (for example,`.filter(object => object.primaryKey.exactMatch(PrimaryKey))` ).

> To check whether a property is `null` or `undefined`, use the `hasProperty()` method.

[API Object Sets Docs](https://www.palantir.com/docs/foundry/functions/api-object-sets#filtering)
