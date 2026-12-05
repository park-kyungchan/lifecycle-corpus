---
title: "Limiting imports across namespaces"
source_url: "https://community.palantir.com/t/4411"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2fa8104e2b7c917108915a62d5e4725452a7ae2e1fa8b5a0851809f797c0b080"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Limiting imports across namespaces

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-07T16:54:26.782Z updated=2025-07-07T16:54:26.782Z -->

I have a number of namespaces in my environment, dev, qa, prod, etc. I would like to set up my environment so resources can be imported between projects within a single namespace but cannot be imported between namespaces. I don’t want dev data to end up in prod for example.

How can I best accomplish this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-08T09:05:50.194Z updated=2025-07-08T15:53:12.906Z -->

hey.

i think the best way to do this is using markings. if you,

1. apply a distinct marking on each namespace that all users have access to,

2. apply a marking constraint to every project which denies the markings for other namespaces.

then the marking on the namespaces inherit down to datasets contained, and importing the dataset into a different namespace would violate the marking constraint and throw.

to apply a marking to a namespace you’ll need to curl the compass updateResourceMarkings endpoint directly probably, and for marking constraints on projects you can configure this in project templates for newly created projects, and configure in the UI or in a script through updateProject for existing projects.

let me know if that makes sense

angus
