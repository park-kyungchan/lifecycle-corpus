---
title: "Can I customise the 'No Objects Found' view for the Gantt Widget in Workshop?"
source_url: "https://community.palantir.com/t/625"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "14cfdd5ba6822a23b4d3bb56df49a580701ee6827a483c64b4fcfe2e35d718b2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I customise the 'No Objects Found' view for the Gantt Widget in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-03T15:57:02.414Z updated=2024-07-03T15:57:02.414Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/bd32592a9af1be125f34a20c6e78b24438008002_2_690x228.png)image2134×706 22.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/bd32592a9af1be125f34a20c6e78b24438008002.png)

Hi there, is there any way to customise the ‘No Objects Found’ view for the Gantt widget in Workshop?

For the example, in the same way that we can customise the ‘No Objects Found’ view for the Object List widget.

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-03T17:03:05.435Z updated=2024-07-03T17:03:05.435Z -->

This is not currently supported, but there is a slightly involved workaround you could try:

1. Create boolean variable that uses a variable transformation to see if the object set is empty

2. Use that variable to drive conditionally visible sections

3. When empty display a custom state built from widgets (Markdown widget likely)

4. When not empty display gantt chart as normal
