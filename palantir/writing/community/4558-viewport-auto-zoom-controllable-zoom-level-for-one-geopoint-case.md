---
title: "Viewport Auto Zoom: Controllable Zoom Level for \"One Geopoint\" Case"
source_url: "https://community.palantir.com/t/4558"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "81003d91e169a0eef50a469dcd8afa23463bb5fc0e15c18af6a566fc3a17bb3f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Viewport Auto Zoom: Controllable Zoom Level for "One Geopoint" Case

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-22T01:49:29.624Z updated=2025-07-22T01:49:29.624Z -->

*Note: In the below explanation, I use the word “zoom level” to refer to the label shown on the scale in the bottom-left corner of the map. I know that this language isn’t precise, since the scale has both a width in pixels and a label (i.e., the label alone doesn’t identity a unique zoom level), but hopefully it communicates my intent well enough.*

When using the viewport auto zoom feature of the [Map widget](https://www.palantir.com/docs/foundry/workshop/widgets-map/#interface), I have observed the following behavior.

> When the initial zoom level is greater than 1 kilometer, and the data is filtered down to contain exactly one unique geopoint, the auto zoom defaults to 1 kilometer.

This is a sensible default for many use cases, but for other use cases, a closer zoom level (e.g. 100 meters) would be preferable when displaying one point.

It would be great if there were a way to customize this behavior to match the needs of the use case!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-22T16:28:31.201Z updated=2025-07-22T16:28:31.201Z -->

Hello, thank you for the feedback.

We have heard similar requests where users have wanted the auto zoom to stay at a *more distant* zoom level, so it is helpful to know that some cases may require the opposite. We are planning to make some updates to our auto zoom configuration so we will take this point into consideration as well.
