---
title: "Auto-increment Integer Primary Keys in Ontology"
source_url: "https://community.palantir.com/t/1849"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4a538a8afbc5448de97c81b31f0334b0a8c1eeae190600f3f4e40e4fdf8410d3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Auto-increment Integer Primary Keys in Ontology

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-12T14:10:25.269Z updated=2024-11-12T14:10:25.269Z -->

hi!

Checking if there’s updated guidance on having sequential integers as object primary keys/auto-increment?

I’m currently trying to force this behaviour using functions - i.e. find the max existing PK and increment by 1, but wanted to check if there are any GA/w.i.p product features we can leverage here?

E.g. have we considered “Unique Identifier” support for Integer PKs just like string PKs in Ontology Action forms?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-13T20:11:56.595Z updated=2024-11-13T20:12:36.565Z -->

Actions allow auto-generating string UUID primary keys but don’t have first-class support for integer primary keys.

You can achieve the desired behavior using a function-backed action by querying the largest current primary key and then generating the next object with an incremented integer but this could lead to your actions failing based on conflicting edits and you may have to retry the actions if the actions are run frequently.
