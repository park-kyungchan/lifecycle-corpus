---
title: "When writing unit tests for Functions on Objects, can I overload the Object constructor?"
source_url: "https://community.palantir.com/t/204"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "206478b518edee18fad63cdf41027e29cac384de7f77c493a7f6f38fcf8e9e6c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# When writing unit tests for Functions on Objects, can I overload the Object constructor?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-07T11:39:53.377Z updated=2024-05-07T11:39:53.377Z -->

Hey just double checking can we use `whenObjectSet` whilst overloading the object set constructor?

I.e.

```
const MockObj Objects.create().ObjType('mock');

whenObjectSet(Objects.search().ObjType([MockObj])).thenReturn([MockObj])

```

I want to test my function that:

Takes objSet as input

calls .all() and applies filter

and returns a filtered object set

It currently gives me something like:

```
TypeError: Converting circular structure to JSON
        --> starting at object with constructor 'ObjTypeImpl'
        |     property 'osp' -> object with constructor ...
        |     property 'createdObjects' -> object with constructor 'Array'
        --- index 0 closes the circle
        at JSON.stringify (<anonymous>)

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-07T11:41:10.508Z updated=2024-05-07T11:41:10.508Z -->

Got it!

So you just need to do:

```
const MockObj Objects.create().ObjType('mock');

MockObj.rid = 'mockval'

whenObjectSet(Objects.search().ObjType([MockObj])).thenReturn([MockObj])

```

I.e. just give the mock object an rid value.
