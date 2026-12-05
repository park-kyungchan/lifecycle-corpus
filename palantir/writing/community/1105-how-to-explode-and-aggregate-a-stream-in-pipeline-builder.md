---
title: "How to explode and aggregate a stream in pipeline builder"
source_url: "https://community.palantir.com/t/1105"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a3d7376bdcc0e25c194fffaa712d907690edeeb85b2ee561db11249420eb64a9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to explode and aggregate a stream in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-21T17:00:52.937Z updated=2024-08-21T17:00:52.937Z -->

question about aggregating on a stream

**what we are trying to do:**

we have two datasets: a stream dataset `streamA` and static dataset `staticB`

`streamA` has a column containing string arrays `keys` and `staticB` has a column containing strings `key`

we want to join `streamA` with `staticB` when `key (staticB)` exists in `keys (streamA)`

then we want to create a new column in `streamA` containing all values in `key (staticB)` that exists in `keys (streamA)` called `joinedKeys (streamA)`

**how we are doing it:**

1. 

we applied an `assign timestamps and watermarks` transform on `streamA`

2. 

we are exploding `keys (streamA)` into `exploded_key (streamA)` then joining with `staticB` when `exploded_key (streamA) = key (staticB)`

3. 

then we are using `aggregate over window` with parition `paritionCol (streamA)`, window type `session event time window` and window gap `1 millisecond` and no lateness defined

4. 

then we collect distinct array of `key (staticB)` as `joinedKeys (streamA)`

**what’s the problem:**

we did not see any data when defining the window this way - should it be defined differently?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-29T14:24:04.023Z updated=2024-08-29T14:24:04.023Z -->

Can you explode array, join on key, and then collect using the stream’s PK?
