---
title: "Changing Id datatype for Object Locator Prefill in Slate"
source_url: "https://community.palantir.com/t/1752"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "961250d10675b8468ba1f17856039f0e8b7f00810ad6b2b3e74c60e313c05b0d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Changing Id datatype for Object Locator Prefill in Slate

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-05T10:09:32.842Z updated=2024-11-05T10:09:32.842Z -->

Hi team,

Following the documentation [here](https://www.palantir.com/docs/foundry/slate/widgets-platform/#object-locator-prefill) for providing object references, is there any way that we can specify the data type of the id?

In particular, I am looking at specifying the difference between `int` and `long`. Since typescript uses the notion of numerics, it seems like all numerics will be treated as `int` when making the query, which would not work for objects that have `long` types for their pk.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-05T20:50:03.412Z updated=2024-11-05T20:50:03.412Z -->

Currently, the Action widget Object Locator prefills only support the following Primary Key value types:

- Boolean

- Integer

- Double

- String

Until further support is added, we recommend [using OSDK via the Functions tab](https://www.palantir.com/docs/foundry/slate/concepts-osdk/#using-the-ontology-sdk-osdk-in-slate) to apply Actions as OSDK provides more expansive type support.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-12T07:45:06.467Z updated=2024-11-12T07:45:06.467Z -->

I am trying to use OSDK in slate to do so but I am facing the same error. Is there anyway I can cast the datatype to a Long type in slate functions?

I am trying to bring in the “@foundry/functions-api” library into slate so I can cast the value into a Long type, but it seems that this library is not available within slate functions.
