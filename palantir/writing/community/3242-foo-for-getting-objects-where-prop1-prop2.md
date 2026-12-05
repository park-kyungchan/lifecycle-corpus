---
title: "Foo for getting objects where prop1 = prop2"
source_url: "https://community.palantir.com/t/3242"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "04408e7de706f586dabbf37a2dc0bdd9d5f927a0ce1b659ae456329edb129f83"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Foo for getting objects where prop1 = prop2

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-20T19:49:50.962Z updated=2025-03-20T19:50:19.592Z -->

I’m writing an Ontology function that returns a subset of an Object set, where the objects have property 1 = property 2.

Eg.

```
@Function()
    public getFulfilledOrders(): Promise<ObjectSet<PO>> {
        const fulfilledOrders = Objects.search().PO().filter(order => 
            (order.quantityOrdered.exactMatch(order.quantityReceived)
        );
        return fulfilledOrders;
    }

```

I can’t get to seem the syntax working despite trying out different variations of this filter. Is it not possible to compare two different properties in a filter on an object set?

The alternative is to loop through the object set but that would likely be more computationally expensive.
