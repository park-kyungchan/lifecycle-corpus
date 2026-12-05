---
title: "Right clicking on a table to open overlay"
source_url: "https://community.palantir.com/t/1440"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "61369d83672570a605fbf17062fa7e1233caa4a018854f41029c9d66fdbad5db"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Right clicking on a table to open overlay

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-03T21:08:08.349Z updated=2024-10-03T21:08:08.349Z -->

Hello! I have an object table. If you select an object in the table, it opens an embedded module that displays said object. However, I’ve configured right-click actions so that if you right click on a selected object, it opens an overlay.

The problem is, in order to right click and open the overlay, the object first has to selected, which automatically opens the embedded display module. So I need to first close the module and only then right click on the object to open the overlay.

I was wondering if anyone knew of a less burdensome way to do this. Ideally I could just mouse over an object in the table to be able to right click it.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-16T00:13:30.907Z updated=2024-10-16T00:13:30.907Z -->

A couple suggestions:

Rather than having the action to open the module occur on selection, you could have a button that does this, allowing the select to occur and then the user can either right click or click the button. Alternatively, you could add the module open as an additional action in the right click menu.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-17T00:42:34.855Z updated=2024-10-17T00:42:34.855Z -->

I’ll try that, thanks very much!
