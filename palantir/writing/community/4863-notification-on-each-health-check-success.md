---
title: "Notification on each health-check success?"
source_url: "https://community.palantir.com/t/4863"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cadeb6305c92d7e636d47bec40b7186829afd34139439cf6d4dde74f2c3a05b0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Notification on each health-check success?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-08-26T07:21:55.182Z updated=2025-08-26T07:21:55.182Z -->

I would like to be notified whenever a health-check succeed on a given resource (schedule, dataset, etc.).

Example usecase: Data is exported outside of Foundry, to downstream consumers, every day. They are not day-to-day users of Foundry but have an account on Foundry.

They would like to get a confirmation via email that the data was exported/the schedule ran.

Given a schedule may ran, but not actually build anything (because everything is up to date) they can’t differentiate if `a schedule ran and there was nothing to process` vs `someone mistakingly modified the schedule`. This would be useful to build trust, at least until the pipeline is stable and everything works as expected.

Is it possible to receive a notification on “success” of a health-check ? On each run ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-27T09:09:41.046Z updated=2025-08-27T09:09:41.046Z -->

Hi, this is not possible right now.

We’re tracking it internally, but we have no timeline for the feature.
