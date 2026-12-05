---
title: "Does Contour output gets refreshed when Automate sends Notepad (containing Contour outputs)?"
source_url: "https://community.palantir.com/t/1557"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bf9a77f47dbe9e65cac322a62404f5c8ff8beaca4f3c2a26871aec59a701c047"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Does Contour output gets refreshed when Automate sends Notepad (containing Contour outputs)?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-16T07:53:18.678Z updated=2024-10-16T07:53:18.678Z -->

Hi, I have a following setup to send daily report to some users.

- Contour analysis whose input dataset is updated on daily basis

- Notepad which contains the above Contour outputs (like charts)

- Automate which sends an email to some users on daily basis → The above Notepad is attached to this email

In this case, does contour outputs in the notepad get automatically updated when the email is sent? My understanding is that Contour outputs can be updated only when someone (manually) opens the URL, but wondering if Automate does handle it somehow.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-16T19:17:03.792Z updated=2024-10-16T19:17:03.792Z -->

Hi @user, the contour boards should be updated with the latest data! The exception to this is if the widget has been locked via the “lock data” option in the footer.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-17T00:26:29.371Z updated=2024-10-17T00:26:29.371Z -->

Thanks @user , that’s great to know!
