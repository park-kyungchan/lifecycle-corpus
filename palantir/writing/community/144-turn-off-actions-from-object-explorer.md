---
title: "Turn off actions from Object Explorer"
source_url: "https://community.palantir.com/t/144"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "20a284615333168a23a9c8f9207bfc50d8141d7244a5ee7fac8890c97000d9af"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Turn off actions from Object Explorer

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-23T14:00:54.620Z updated=2024-04-23T14:00:54.620Z -->

Hello! Is there a way to turn off the actions button from Object Explorer? Even better would be if I can limit who can run actions from Object Explorer to a specific group (maybe admins)? Thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-24T10:03:54.113Z updated=2024-04-24T10:03:54.113Z -->

Hi, thanks for reaching out! Unfortunately, I don’t believe we support hiding the actions button in Object Explorer.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-24T10:26:33.105Z updated=2024-04-24T10:27:10.864Z -->

Although there is not currently a way to turn off the actions button from Object Explorer, it is possible to prevent individual Action Types from appearing in the Actions dropdown.

This only works for Action Types that accept an Object input (so not actions that create objects), and cannot be configured to be group-aware.

You can test this out by adding the `hubble-oe:hide-action` typeclass to the object parameter in your Action Form. More information about this typeclass and how to apply it to an action type can be viewed [on our public docs](https://www.palantir.com/docs/foundry/object-link-types/metadata-typeclasses/#:~:text=hubble%2Doe,hide%2Daction).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/4bd5f978b3d8d1550d0eeb36d3fbc76d8a2191ea_2_690x430.png)image1832×1142 124 KB](https://canada1.discourse-cdn.com/palantir/original/1X/4bd5f978b3d8d1550d0eeb36d3fbc76d8a2191ea.png)
