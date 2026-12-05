---
title: "How do I know which Ontology an Object Type belongs to?"
source_url: "https://community.palantir.com/t/1127"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3eada5e96b370a5bfb37c4927d2822f0f09cdb143a53fd741df1b1e8dd46a370"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How do I know which Ontology an Object Type belongs to?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-23T15:48:45.608Z updated=2024-08-23T15:48:45.608Z -->

I have an object, but for API calls, be able to pick it in specific UIs like core repository for importing it, etc.

I need to know which Ontology it belongs to. How can I know which Ontology a given Object Type belongs to ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-27T12:15:01.599Z updated=2024-09-27T12:15:01.599Z -->

The Ontology Manager will only show ontological resources from one ontology at a time.  To see the details of the ontology the object type is in, you  can navigate to the Ontology Manager homepage.

On the `/ontology/home/advanced` page (called “Ontology Configuration” in the homepage sidebar) there’s a section that lets you copy the ontology rid or API name to the clipboard.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-09-27T13:31:36.917Z updated=2024-09-27T13:31:36.917Z -->

The question is rather the opposite: If someone give me a link to an Object Type, then I don’t know which Ontology it belongs to.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-09-27T14:51:40.529Z updated=2024-09-27T14:51:40.529Z -->

If you get a link to an object type, OMA detects which ontology it is in and (if your working state is empty) opens the correct ontology and then navigates to the requested object type.

Therefore, if you click a link to an object type and then go the homepage, you will know which ontology the object type is in.

However, I fully understand that this is very implicit and requires you to understand a little bit about how OMA works internally, so it’s not a great UX. Ideally, we would have some indication of currently selected ontology regardless of which page you are viewing.
