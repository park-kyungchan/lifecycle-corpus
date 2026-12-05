---
title: "How do I pass a UTC timestamp via URL Parameter in Workshop?"
source_url: "https://community.palantir.com/t/139"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a2d90fcb4c58620b49dd716bf408388b124734bb170a3ab4bbfcddbf303ea2ee"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I pass a UTC timestamp via URL Parameter in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-22T15:14:47.180Z updated=2024-04-22T15:16:20.473Z -->

I have generated a list of URLs for users to drill into some specific “versions” of a Workshop application, by pre-filling a url parameter with some timestamp coming from a pipeline via [Workshop Routing](https://www.palantir.com/docs/foundry/workshop/routing/).

For instance `MY_FOUNDRY/workspace/module/edit/ri.workshop.main.module.xxx/page?ts=<some_timestamp>`

This timestamp seems to be interpreted as a the user’s local time timestamp and not a UTC timestamp. The timestamp I generated are UTC timestamps, so I want those timestamps to be generated as UTC and not local time.

How can I make Workshop to interpret timestamp passed by parameter as a UTC timestamp ?

Note: I could pass the timezone in the timestamp by `+00:00` but those URLs were already generated, so it’s “too late” e.g. `?ts=2020-01-01+12%3A30%3A30.000001%2B00%3A00`

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-29T12:18:28.226Z updated=2024-04-29T12:18:28.226Z -->

Hi Vincent, like you mentioned timestamps passed by URL parameters are interpreted in the specified timezone if the timezone is included in the passed timestamp string, or default to user’s local timezone if timezone is not specified in the timestamp.

To parse timestamp strings without timezone as in UTC timezone, you can:

- switch the URL parameter variable to be a string variable

- use variable transform’s “cast” operation, it allows you to specify a static timezone that the timestamp string should be interpreted in
