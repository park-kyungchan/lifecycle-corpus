---
title: "Can I pre-register users in bulk?"
source_url: "https://community.palantir.com/t/1468"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "25e9dd841a93154539d640e6324af1e099397bd2606900df61309691224f8d03"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I pre-register users in bulk?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-07T12:38:51.399Z updated=2024-10-08T17:35:47.366Z -->

If I have a list of users and their emails (in a csv, for example), can I pre-register them in one go instead of one at a time?

I’m using the ‘Pre-register’ button on the top right when on Platform Settings > Users.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-08T19:51:15.179Z updated=2024-10-08T19:51:15.179Z -->

After clicking the Pre-register button and bringing up the preregister dialog, there should be an “Add user” button that lets you add more than one user at a time.

If you have scripting knowledge, you can also try this for a test user in the UI, and then update the generated network request with your desired list of users. (The relevant endpoint is `/preregister/users/bulk`.)
