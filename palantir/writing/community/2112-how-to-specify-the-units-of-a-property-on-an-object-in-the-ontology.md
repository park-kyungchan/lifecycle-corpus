---
title: "How to specify the units of a property on an object in the ontology?"
source_url: "https://community.palantir.com/t/2112"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0ae3e9566e38d64d05d900ddbf43e0d9312a428ae513af94e0d95c9ac6acbb7d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 6 regular posts); usernames omitted."
---
# How to specify the units of a property on an object in the ontology?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-06T08:52:01.298Z updated=2024-12-06T08:53:07.256Z -->

We’re developing a workflow in which the user will use a Workshop application to enter some data to populate the properties of an object in the ontology.

Two of the properties of the object type are *width* and *depth*. At the moment, we’re prompting the user to ensure these dimensions are in centimetres, but it would be better if we could specifically define the properties to use centimetres.

I’m wondering if anyone has had a similar use case, and could share some advice? We’ve thought about using *value types*, but uncertain if this is the best way to go!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-06T14:11:56.950Z updated=2024-12-06T14:12:59.171Z -->

You can do this using [Value formatting](https://www.palantir.com/docs/foundry/object-link-types/value-formatting/), where you can specify the unit. This will show a value of `8` as `8cm` in workshop or other ontology-aware applications. On some units it will also allow you to choose different formats of the same unit, so `8 hours` versus `8h`.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/03da1e25733a63d44726b8c88bc62a6e494c0b93_2_690x367.png)image788×420 19.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/03da1e25733a63d44726b8c88bc62a6e494c0b93.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-06T19:38:37.026Z updated=2024-12-06T19:38:37.026Z -->

Similar to @user 's process, once struct properties are GA,  another alternative is to create a struct property type with 2 fields- one for the value and the other to represent the units.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-12-07T17:51:18.598Z updated=2024-12-07T17:51:18.598Z -->

While using a structured field is certainly feasible, I would recommend following @user’s suggestion—have two columns per dimension (measurement as Double, unit type as String).

This will make things easier for pipelines/workshop aggregations/etc.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-12-10T17:36:29.371Z updated=2024-12-10T17:36:29.371Z -->

Thanks all - really helpful suggestions for our workflow ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)
