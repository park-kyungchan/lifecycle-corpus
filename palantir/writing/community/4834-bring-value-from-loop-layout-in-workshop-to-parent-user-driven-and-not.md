---
title: "Bring value from loop layout in Workshop to parent ? User driven and not?"
source_url: "https://community.palantir.com/t/4834"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "00cd4a305c2c4cd71bc226383b35a9f8be8ed094963c17314c0454cd9da7a2e9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Bring value from loop layout in Workshop to parent ? User driven and not?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-08-20T11:47:44.903Z updated=2025-08-20T11:47:44.903Z -->

I have a workshop application where I’m using the loop layout to have multiple time another workshop, with different objects as input (for example as a way to create a dynamic form based on some objects).

I would want a way for a user to:

- being able to select one of the “loop instance” object, so that I can continue the workflow in the parent (so, user-event driven “move variable from child to parent”)

- accumulate the variables of multiple “loop instance” into a single variable, to continue the workflow in the parent (so, automatic “move variable from child to parent”)

How can I do this ?

The docs speak about a “Share variable”: https://www.palantir.com/docs/foundry/workshop/loop-layouts#share-variables

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-08-20T11:47:49.024Z updated=2025-08-20T11:48:31.726Z -->

Those are 2 different cases:

### User-driven event - “Select one of the loop instance” or “accumulate on click”

The idea is to have:

- In the parent, a variable called “selected item”, passed to all the loop instances

- In each loop instance workshop, have a variable that contains the “value to put in the ‘select item’ variable if the user select this loop instance”.

- A button or some event that triggers a “set variable” effect, that will copy paste the content of the prepared variable into the “selected item” variable. As this variable is shared with the parent and the other loop, this should propagate.

As a pragmatic example, it is possible to create a shopping-cart like experience.

- In the parent, you create an empty object set variable, which represents the current selection = `Selection`

- In each loop instance, you create a “selectionWithItem” which is an union of the current selection (shared across all loops instances) and the current object display in the current loop instance `selectionWithItem = Selection + current object`

- On click of a button you “set variable” to replace `Selection` by `selectionWithItem`

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/239f0f9fc5b3c88078d7be84277e7b656bc31c36_2_483x500.png)image634×655 42 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/239f0f9fc5b3c88078d7be84277e7b656bc31c36.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7093da6bd77c8524371e18c72a48a08ec07a4267_2_431x500.png)image485×562 33.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7093da6bd77c8524371e18c72a48a08ec07a4267.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/104bf5c956127250ffc915350bd476be3df74649_2_690x457.png)image1002×664 11.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/104bf5c956127250ffc915350bd476be3df74649.png)

### Automatic - “surface values of children in parent”

To my knowledge, there isn’t a way to do this easily today.

For example, if each of the loop instance has a text field, I can’t easily bring all those values up in the parent as an array.

I’m curious if anyone managed to find a way to circumvent it.
