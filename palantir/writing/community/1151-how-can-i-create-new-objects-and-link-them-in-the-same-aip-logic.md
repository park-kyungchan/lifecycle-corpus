---
title: "How can I create new objects, and link them in the same AIP Logic?"
source_url: "https://community.palantir.com/t/1151"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b37445a9caef491e6143a2071fcfe81a45cff20ef38ba66bcc4ea3e22bfde795"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I create new objects, and link them in the same AIP Logic?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-27T08:31:52.578Z updated=2024-08-27T08:31:52.578Z -->

I need to create a few new objects in an AIP Logic run (for example, tasks to perform). I want then to link those newly created objects to one existing object.

Given I’m using Action for both (“create object B” and “link object B to object A”) but that AIP Logic doesn’t have the RID of the newly created object Bs, how can it create a link nevertheless in the same run ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-09T21:05:40.772Z updated=2024-10-09T21:05:40.772Z -->

Unfortunately actions can’t (currently) return data but  you have a couple of options depending on your setup:

- Use the ‘Filter’ and ‘Retrieve the only object from the object set’ blocks to find the object you just created

- Combine the two actions into one new action that does both and call that instead
