---
title: "User analytics from Workshop to a third-party?"
source_url: "https://community.palantir.com/t/1810"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3659847166881d5c1d79871d05927f126139aadd56a8c8b758c10b2c6280c1e7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# User analytics from Workshop to a third-party?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-08T13:53:25.614Z updated=2024-11-08T13:53:25.614Z -->

I’m using different tools (think, Google Analytics-like) that collect, and analyze user behaviors on applications to improve the user experience.

I would like that on a click of a button, the event configured in Foundry happens, but I would like as well the event to be pushed to this third party, so that I can record the behavior of the users.

Is it possible ?

Quite similar to https://community.palantir.com/t/how-can-i-track-user-adoption-of-my-workshop-application/1318/4 but instead doing the tracking out-of-Foundry.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-08T13:56:49.013Z updated=2024-11-08T13:56:49.013Z -->

If the button is executing an action you can add a web-hook rule to your action to push some data to an external system.

Workshop team is working on adding a first-class solution for exposing usage of Workshop app to builders, we will reply to this issue when that solution is available.
