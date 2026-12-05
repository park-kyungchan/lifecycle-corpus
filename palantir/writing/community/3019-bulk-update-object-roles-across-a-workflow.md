---
title: "Bulk update object roles across a workflow"
source_url: "https://community.palantir.com/t/3019"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cf0276c42038dec71fe8adf28c031a6a0d3213619c42c097c9199d095b7545d5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Bulk update object roles across a workflow

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-28T20:01:57.872Z updated=2025-02-28T20:01:57.872Z -->

I saw the recent announcement about bulk updating of submission criteria. That’s great news. One similar suggestion is to add the ability to bulk update the [object role permissions](https://www.palantir.com/docs/foundry/ontologies/ontology-permissions/#overview) across a workflow of object types. We are constantly having to do that and it’s annoying, because its so many clicks.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-28T22:25:07.003Z updated=2025-02-28T22:25:07.003Z -->

Just so I understand correctly, you are talking about the “Object type roles” section in the “Security” tab of an object type in Ontology Manager, right?

Would you be okay with a mechanism like the action submission criteria, where you can copy the information from one object type to a set of other object types, or would you prefer something different, where you pick a set of users/groups and their corresponding roles, then save that for all the selected object types?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-28T22:48:37.707Z updated=2025-02-28T22:48:37.707Z -->

yes, that’s what I’m talking about.

And my preference would be to highlight like 10+ actions, OTs, etc. and apply the Ontology Roles to all of them in 1 go (assuming I’m owner on all those ontology things). For example, we have a group that we now want to apply to a production workflow, but there are 100+ object types and actions, so its going to take a long time and a lot of clicking to update the ontology roles on all these things.
