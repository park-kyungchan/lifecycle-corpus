---
title: "Preserving unedited fields in a bulk-edit action"
source_url: "https://community.palantir.com/t/1692"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "95194893af0f601372d20087b695bbc182193c5803f7751dfa2f658b013f7dab"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Preserving unedited fields in a bulk-edit action

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T15:37:43.981Z updated=2024-10-30T15:37:43.981Z -->

I have an action that modifies objects (allows for multiple objects at once). Editing all properties is not required, and we’re using this to enable users to bulk-edit any given property.

However, even if the other properties are not edited through this action, they are overwritten in the objects to `null` . How can we ensure that only properties with non-null values in the form are edited, and the rest remain unchanged?

Eg. The action form has 3 properties (not required). If I fill out the action form with just Property B = somevalue, the other two properties will have their values reset to null for the selected objects.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-30T17:44:16.052Z updated=2024-10-30T17:44:16.052Z -->

If you switch to backing your action with a function, you should be able to handle this case. You can check to see if the input is null and if so use the original value or not update the field.

Something like this:

```
@Edits(obj)
@OntologyEditFunction()
pubic async editObject(objs: <objType>[], field: string): Promise<void> {
  objs.forEach(obj => {
    obj.property = field ?? obj.property
}
```
