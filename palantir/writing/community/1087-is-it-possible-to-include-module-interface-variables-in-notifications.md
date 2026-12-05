---
title: "Is it possible to include module interface variables in notifications?"
source_url: "https://community.palantir.com/t/1087"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a1478c54d89e8dd78b74f5f6eb033ae30742924ca9f80d8f21189574c3bcf47d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is it possible to include module interface variables in notifications?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-20T20:39:26.182Z updated=2024-08-20T20:39:26.182Z -->

I’d like to configure a notif to open a workshop to a specific location (using module interface variables). Is it possible to include values for module interface variables in the Notification side-effect for an action?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-04T19:46:50.887Z updated=2024-10-04T19:47:55.549Z -->

Its a bit of work, but you would need to use a function backed notification, and generate the link with the module interface variables as link parameters.

As a prerequisite, the action needs to know about the variables, so you need to pass the variables to the action.  Next, you need to write the function backed action and generate a custom link.

here is an example link where I have two promoted variables, one called `openModule`, which is a boolean, and one thats a single object in an object set called: `selected-service-event`

https:///workspace/module/view/latest/?openModule=false&selected-service-event=

Sidenote - to get the rid of the object, you need a function that takes in an object and returns the object.rid
