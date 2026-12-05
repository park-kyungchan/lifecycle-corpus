---
title: "Property Disjunction of 2 object sets"
source_url: "https://community.palantir.com/t/282"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a87e22ba9847e019958d6c50caef1bb4ad2688e87fe6238aed29afe8d39ce9c3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Property Disjunction of 2 object sets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-29T15:47:26.028Z updated=2024-05-29T15:47:26.028Z -->

I am trying to find the most elegant way to do a property disjunction across 2 different object sets (of the same object types) I’ve defined in a workshop module.

E.G. Object Set 1 has the set of distinct property values for Property A [a, b, c]. Object Set 2 has the set of distinct property values for Property A [a, b, c, d]. Ideally I’d like to return the objects from Object Set 2 which contain property values for Property A not found in Object Set 1.

Is there a clever way to do this without writing a single use function for this operation?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-29T16:07:46.357Z updated=2024-05-29T16:07:46.357Z -->

We can do this by leveraging the Set Math features of Object Set variables in workshop.

Define Array Variable “Property A - 1” as an object set aggregation from Object Set 1. Define Object Set 2-A-1, as Object Set 2 filtered with your array variable above. Then, you can create a new variable, starting from Object Set 2, and combine with another object set. Select your recently created “Object Set 2-A-1” and then you can choose to subtract those objects from your starting object set.

Depending on your circumstance you can probably do this in fewer steps too, but that should do what you asked. Using the right combination of union, intersect, and subtract on object sets you can get precise sets pretty efficiently.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-29T16:21:11.725Z updated=2024-05-29T16:23:00.473Z -->

Thanks @user I’ll play around with this and I think this works. I misunderstood your response at first, so I’ve edited my answer!
