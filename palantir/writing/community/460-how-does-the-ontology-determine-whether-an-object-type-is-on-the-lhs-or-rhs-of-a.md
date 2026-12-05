---
title: "How does the ontology determine whether an object type is on the LHS or RHS of a link type?"
source_url: "https://community.palantir.com/t/460"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c5edda2021648090afe648eb28caebfe6e649f21e7929fca998579c99dee303d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How does the ontology determine whether an object type is on the LHS or RHS of a link type?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-19T09:21:38.243Z updated=2024-06-19T10:20:31.231Z -->

Hi there! I’m having a marketplace error which apparently requires a specific right-side/left-side order within links.

The error is "`[link type name] requires [some rid], but [some other rid] was provided"`. Another user mentioned they fixed this error by “inversing the order of the objects in the link definition”, without changing the cardinality of each object type.

However, I am struggling to do this: I’ve tried recreating my link starting from either one of the objects, but it always ends up in the same undesirable order (in my case, with the “many” object on the left and “one” on the right) when I save.

Does anyone know how I can specify this order? Or is this a red herring? Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-19T12:14:54.989Z updated=2024-06-19T12:14:54.989Z -->

To give some more context, in case the right/left thing is a red herring:

- There are 3 object types (lets call them C, T, U) that are being used in links with this error.

- The erroring links (one to many) are U->T and C->T.

In marketplace:

- C’s properties, including primary key, seem to all be mapped without error.

- T’s properties, including primary key, seem to all be mapped. However, some of them (not including PK) are giving an error: `The configured parent object type does not match the expected parent object type`.

- Only 4 of U’s properties (of which there are nearly 200) appear in Marketplace. These do not include the PK. They are mapped without error.

I would assume the error is coming from T, given it’s the commonality between links, but U’s lack of PK is suspicious…

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-21T13:19:47.682Z updated=2024-06-21T13:19:47.682Z -->

Fixed! Ultimately the LHS/RHS issue was indeed a red herring. The problem came from mapping multiple marketplace inputs to the same object type (in this case, mapping both T and T2 to T).
