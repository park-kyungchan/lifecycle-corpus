---
title: "Setting an object property to Null in an Ontology Action"
source_url: "https://community.palantir.com/t/2223"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "274e1838cd13499807f55679579bbb0c912bac2c812300ad5bd83cb2a3422d5c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Setting an object property to Null in an Ontology Action

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-16T14:31:23.413Z updated=2024-12-16T14:31:23.413Z -->

We want to set an object property value (of type Date) to `null` in an Ontology Action-type.  In the rules section of the action, you can specify static values (i.e. a fixed date), but it does not allow you to specify a `null` value so how do we do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-16T14:32:38.855Z updated=2024-12-16T14:32:38.855Z -->

There are currently 2 ways to do this.

1. This preferred way is to use a function for your action. This allows for great flexibility including setting properties to `null`. The downside is that you need some familiarity with the typescript language.

2. You can also create a new (Date) parameter without a default value. It will automatically default to a `null` value. You can set it to not be visible in your form, and then simply assign the object property this new parameter value.
