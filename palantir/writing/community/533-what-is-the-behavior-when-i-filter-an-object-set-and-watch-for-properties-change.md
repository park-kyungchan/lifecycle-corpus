---
title: "What is the behavior when I filter an object set and watch for properties change?"
source_url: "https://community.palantir.com/t/533"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9114681ad3ec03e580aab63a25d891457ae783eac596484370a6f058f94805d3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What is the behavior when I filter an object set and watch for properties change?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-26T13:20:18.317Z updated=2024-06-26T13:28:26.948Z -->

I’m trying to setup 2 Automate to trigger after each other.

Assume I have an object A with `{"status": "STARTING", "result": null}`.

[1] I have an Automate that looks for new objects, and somehow edit its properties to `{"status": "IN PROGRESS", "result": null}`

[2] Then I have an Automate that will edit the objects to `{"status": "FINISHED", "result": 42}`

This automate is configured as:

- Dynamic Object Set, filtered for `status == IN PROGRESS`

- Watch for property to monitor = `status `

What will be the behavior ? Do I need to tick “Objects added to set” as well ?

For instance, I could see 2 ways this get processed:

1. Whenever the object gets its status to `IN PROGRESS` the filtering condition will include the object in the set, but the status wouldn’t have changed since the object is in the set (like the object was included with the `IN PROGRESS` status and this status didn’t change since). So the automation won’t trigger.

2. Whenever the object gets its status to `IN PROGRESS` the filtering condition will include the object in the set, but given we watch for status updates and that the object just had an update on the “status” property, then automation will trigger.

What is the right way to see that ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-26T13:28:07.182Z updated=2024-06-26T13:28:16.862Z -->

To what I see [here](https://www.palantir.com/docs/foundry/automate/condition-objects/#objects-added-to-set), `That means when disabling both options, only objects that already were in the object set and that remain in the object set after modification will trigger the automation.`

So indeed, if I watch a particular property, but the object just got in the set, this won’t trigger the automation until I tick the “trigger on new object of the set” option.

So 1. is the right way to see it.
