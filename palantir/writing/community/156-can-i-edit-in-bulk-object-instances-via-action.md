---
title: "Can I edit in bulk Object Instances via Action?"
source_url: "https://community.palantir.com/t/156"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9f952387396d5bcf316805174604aa232f998a5652ef2b745bfb14afab238677"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I edit in bulk Object Instances via Action?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-25T08:59:19.854Z updated=2024-04-25T08:59:19.854Z -->

My users need to edit one field across multiple objects instances, with as less click as possible as they need to do that often. I would like to have one action that edits N objects instances and change the value of one (or multiple) properties for all those objects in one go.

How can I achieve that ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-25T09:54:38.413Z updated=2024-04-25T10:03:36.938Z -->

Assuming you have an action that takes 2 parameters:

- One object reference (the object to edit)

- One parameter (the value to overwrite the properties with)

You can bulk edit objects by

- toggling on the “allow multiple values” on the Object Reference.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/d0d40a7d9f3d114ba48814c4dbcaf4fbaaa2e770_2_690x350.png)image897×455 17.2 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d0d40a7d9f3d114ba48814c4dbcaf4fbaaa2e770.png)

- **OR** selecting “Object Set” as a type for the parameter

![image](https://canada1.discourse-cdn.com/palantir/original/1X/9ab235bfd23681039f8b538a8a75a1d6ae535532.png)

To clarify the difference between those “Type” of parameters :

- An Object reference is one object instance

- An Object reference with “allow multiple values” is an array of Object References

- an Object Set is a single reference to a “given set of object”. As a general comment, Object Sets are more efficient at high scales.

At time of writing, you can edit 10k objects instances at maximum in one submission, documented [here](https://www.palantir.com/docs/foundry/action-types/scale-property-limits).

*Note bis*: if other variables (e.g. the default value of the parameter to overwrite) were dependent on this object reference, you might need to edit them accordingly.
