---
title: "Best practice for Java Transforms"
source_url: "https://community.palantir.com/t/1745"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b764a3bd686b8b852857776855c0034b936b1ff71b61c78d4bde94c1f68d868b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Best practice for Java Transforms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-04T17:16:09.959Z updated=2024-11-04T17:16:09.959Z -->

I’m trying to write an Incremental Java Transform, and want to understand what the best practices are for doing so.

In the documentation [here](https://www.palantir.com/docs/foundry/transforms-java/incremental-transforms/), it seems like we have to write methods to handle and decide ReadRange and WriteModes based on the input. This seems to reproduce Python’s `@incremental` annotation logic.

Is the best practice then to re-do this logic via these methods or is there something smarter to do here? It feels like the alternative is hardcoding WriteMode and ReadRange which doesn’t feel as flexibile as the `@incremental` python annotation

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-04T17:17:25.592Z updated=2024-11-04T17:17:25.592Z -->

Fwiw, AIP assist does the switch/case methods from the docs (as expected)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-04T17:24:19.845Z updated=2024-11-04T17:24:19.845Z -->

The flexibility and verbosity of Java transforms do require you to implement your own incremental logic. You can make it slightly less verbose by using [fall throughs](https://stackoverflow.com/questions/13774446/how-to-do-a-case-with-multiple-conditions) for conditions you want to be handled in the same way.

The upside is that you can implement more opinionated logic for how to handle incrementality than would be available to you in Python Transforms using the `@incremental` decorator (e.g. if you want to snapshot if more than X% of your inputs change or on the third Tuesday of every month).
