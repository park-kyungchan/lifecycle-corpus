---
title: "\"Create Links\" Action vs. Modify Action to establish links between objects"
source_url: "https://community.palantir.com/t/1510"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f67b0d2b52a9f62c187153d39cf06b854852c3581454c125a8f3ea0b90b27199"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# "Create Links" Action vs. Modify Action to establish links between objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-10T17:31:16.025Z updated=2024-10-10T17:31:16.025Z -->

What are the trade offs between:

Option 1: “Creating a Link” between objects via a Create Link(s) Action.

Option 2: Setting the foreign keys that establish that link via a Modify Action.

I think I would only use Option 1 in a M:M scenario, since I can’t use Option 2 in that case. In fact, I would probably even attempt to create an Object in the ontology to work as a join table that I would then edit with actions, but that would probably break a of functionality you get with the M:M link…

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-14T13:57:56.673Z updated=2024-10-14T13:57:56.673Z -->

I think you’re right. I have never used the Option 1 except for M:M scenarii. And the downside of Option 1 is that this does not support GPS (Restricted views) for the dataset backing the link. Which is annoying when you have RVs on both linked objects. In that case, you would need to hash the primary keys of both objects so that at least, you only surfaced hashed values to users. But still not ideal.
