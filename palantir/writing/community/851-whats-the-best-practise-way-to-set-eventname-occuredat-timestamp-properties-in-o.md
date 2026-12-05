---
title: "What's the best-practise way to set [eventName]OccuredAt Timestamp Properties in Ontology Edit Functions"
source_url: "https://community.palantir.com/t/851"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ab70bcca8a4a92a4a84ed70cf93aa0c0710f9d37ac913134980302fde7f846f3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What's the best-practise way to set [eventName]OccuredAt Timestamp Properties in Ontology Edit Functions

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-29T00:53:57.324Z updated=2024-07-29T00:53:57.324Z -->

I’m trying to write an ontology edit function to set a property as the current dateTime when the function is called.

My current attempt at doing this is the following:

```
object.eventOccuredAt = new Date().getTime()

```

But the linter is complaining at me because you can’t assign a Number to a Timestamp.

Can someone remind me how we can easily convert the current time into a timestamp please?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-29T02:11:35.811Z updated=2024-07-29T02:11:35.928Z -->

I think that you actually want to use the following:

```
import { Timestamp } from "@foundry/functions-api";

...

Timestamp.now()

```

`LocalDate.now().toTimestamp()` will result in 00:00 AM UTC on the current date, regardless of the current time. That is probably not what you want!
