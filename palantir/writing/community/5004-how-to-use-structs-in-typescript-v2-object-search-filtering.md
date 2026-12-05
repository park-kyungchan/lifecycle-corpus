---
title: "How to use structs in Typescript V2 object search filtering"
source_url: "https://community.palantir.com/t/5004"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c05d4fd4eb7355ee4c833f5841e9d08853635309856cd111a3918d095365a467"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How to use structs in Typescript V2 object search filtering

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-10T12:29:29.510Z updated=2025-09-10T12:29:29.510Z -->

I love the new way of creating functions in Typescript V2. The aggregates in particular are so much easier to understand and iterate through!

However, I have an object with an array of structs as a property that I want to filter on at the point of searching.

Say I have object type A with field `annualFees` which is a struct made of `year: string` and `fees: number`. I know I can do

```
client(objectTypeA).where({
        annualFees: {$isNull: false} // checking that the struct field is not null
}).fetchPage()

```

but could I do something like the following?

```
client(objectTypeA).where({
        annualFees.year: {$eq: currentYearVariable} // checking that there is a struct in the list with year === currentYearVariable
}).fetchPage()

```

Completely get it if it’s not possible because it’s an array of structs, but just curious.

Thanks!
