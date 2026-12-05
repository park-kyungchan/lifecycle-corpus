---
title: "Can I add a URL column in a Workshop Table, that shows the URL stored in a linked object?"
source_url: "https://community.palantir.com/t/1168"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1b04f0068e0091918a9f2835173f7edeabf4093994e2e4cd6d22eade7be36ead"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can I add a URL column in a Workshop Table, that shows the URL stored in a linked object?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-28T16:54:48.379Z updated=2024-08-28T16:54:48.379Z -->

In Workshop, I can setup a column in my object table to display a URL, that is clickable.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/db45fc7b20e6cf6f9f164ced0dca6d9c71ae6f73_2_308x500.png)image344×557 26.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/db45fc7b20e6cf6f9f164ced0dca6d9c71ae6f73.png)

![image](https://canada1.discourse-cdn.com/palantir/original/2X/a/a0969153ccfa2beb044ec4b57c31380cf19efdf3.png)

However, can I reference a property of a linked object ?

For example, if I have a Table of Object As, can I display a column with a button that opens a URL that is stored in Object B’s property “URL” that is linked 1-1 to object A ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-06T10:13:21.114Z updated=2024-09-06T10:13:21.114Z -->

This isn’t currently supported, however this is on our roadmap and we will provide an update here when this functionality is available.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-03-28T20:39:30.472Z updated=2025-03-28T20:39:30.472Z -->

Until a first-class solution exists, you can configure a right-click action on the table row (in the Object Table widget), and generate the link in a variable from the right-click object.  So you wouldn’t have the link in the table as a column, but users would have to right-click on the row, and select the option to open the link.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/3ffa70ac8b3c71e899bf9c3c055e96776df77755.png)image368×227 14.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3ffa70ac8b3c71e899bf9c3c055e96776df77755.png)
