---
title: "Action string input set from multiple choices in a string array variable"
source_url: "https://community.palantir.com/t/902"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ec9cc650b2504a2b02645560f1fef04300220fba6a6a3c362d7bccb8ecc80a19"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Action string input set from multiple choices in a string array variable

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-01T10:30:56.606Z updated=2024-08-01T10:30:56.606Z -->

Hi,

I have an action that takes a string input. The possible values for this string input depend on a few other things in my parent workshop and it is stored as a string array computed through a function (not based on objects). In the action form, I want this string input to be a dropdown/multiple choice selection where possible values come from this computed string array.

Is there a way to do so? In the ontology action configuration, for my string input parameter, under multiple choice, the only available ways seem to be either hardcode all possible values, or compute from an object set, neither of which fits my use case.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-01T10:41:26.196Z updated=2024-08-01T11:43:37.754Z -->

One way is to create your own dialog for action execution through a modal overlay. As in, create a modal overlay with a string selector where possible values are coming from the array variable, and the selected value variable is used as an input to the action which executes upon a button click in the modal overlay.
