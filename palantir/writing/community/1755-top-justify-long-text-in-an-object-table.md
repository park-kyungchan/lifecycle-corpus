---
title: "Top justify long text in an object table?"
source_url: "https://community.palantir.com/t/1755"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83642b1ee51ba2a2ddbd360fd677ff8b29c868e1b54277f2e4c76ce3fb903127"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Top justify long text in an object table?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-05T16:53:55.039Z updated=2024-11-05T16:53:55.039Z -->

We have a few Long Text columns in an object table. When the text gets too long, it looks like WS center justifies the string. Is it possible to top justify the string instead? We’d like to be able to see the start of the string in the table cell as opposed to the middle.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-05T17:12:31.324Z updated=2024-11-05T17:12:31.324Z -->

This is not currently possible. You may want to set the “Number of lines to display per row” config in the “Display & Formatting” section to a higher value.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-05T20:08:01.783Z updated=2024-11-06T22:53:01.790Z -->

Are there any other good workarounds? Have a user who would love(/kind of needs) this feature, and can’t just make the spreadsheet rows infinitely tall.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-20T16:19:09.367Z updated=2024-11-20T16:19:09.367Z -->

Ok update on this!

It looks like this center justification only happens when the user makes edits to the column (we color the column when this happens…maybe that’s related?).

No user edits → column is top-justified (lovely!)

User edits → column is center-justified

Any thoughts? I’m going to see if the strings themselves somehow get formatted/written to Ontology differently to see if I can fix it on my end.
