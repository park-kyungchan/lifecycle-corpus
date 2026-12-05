---
title: "Conditional formatting based on content color code"
source_url: "https://community.palantir.com/t/3055"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2c414d3ca9c9ad043ecb5347e1a2cb2e692f52e30cd3d5bfe5f3526eef1e80d8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Conditional formatting based on content color code

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-05T10:44:49.624Z updated=2025-03-05T11:06:52.134Z -->

I have an object that has a “color” field, which stores an hexadecimal value that a user selected.

I want to display the property in this color. For example if the hexa color is #e74c3c I would like  this to be displayed in red.

The goal of the workflow is to let users have a color picker and display the color in a nice way (for example to use it further in maps to show pins with different colors, annotations on PDFs which should be displayed with different colors, custom React widgets … )

Questions:

- [optional] Is there a way for a user to pick a color easily ? (Is there a color picker widget of some sort we can use in Workshop, for example ?)

- Is there a way to display an hexadecimal code of a color in this color in Ontology Manager ? (to what I see in conditional formatting, we can’t take the the content of a column as the value to use)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/38865d036c80d3c62fdb0a6a7920678e27c4242e_2_690x389.png)image814×459 34.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/38865d036c80d3c62fdb0a6a7920678e27c4242e.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-05T10:58:47.372Z updated=2025-03-05T10:58:47.372Z -->

Unfortunately I don’t think this is something you can do outside of trying to define a huge number of conditional formatting rules.

In terms of hacky ways to achieve this,  the one that springs to mind is just section header colouring. You can set a variable for ‘custom color’ and set that to the property of the object. If you set this to be a **prominent callout header** you should get a decent proxy for the behaviour you want. If you need this in a table-type view you could use a loop layout.

I can’t really think of any other widgets that allow colouring through a variable/property. I did think metric cards may enable this but you still have to define the dynamic colouring as conditional formatting.
