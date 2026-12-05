---
title: "How can I hide the \"Actions\" drop-down when viewing a slate?"
source_url: "https://community.palantir.com/t/463"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d827c3cc29486ca63c5a556beb702a1c7f04ea406fadb2fc2aac926bc2338025"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I hide the "Actions" drop-down when viewing a slate?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-19T14:48:36.963Z updated=2024-06-19T14:48:36.963Z -->

Hey,

I’ve created a Slate application that I’ve shared with my users. However, when they open the application, they see the “Actions” dropdown in the top-right that I use to enter edit mode. Is there a way for me to hide it from them either through configuration or altering the link I share with them?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/b7031f44a927e65a22ffdb8d6c55450f41fa38c3_2_690x388.png)image1474×830 21.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/b7031f44a927e65a22ffdb8d6c55450f41fa38c3.png)

Thanks,

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-19T14:54:32.112Z updated=2024-06-19T15:10:33.357Z -->

If you click into the Settings cogwheel in the upper right corner, you can configure whether the “Actions” button is shown or not in View mode:

![Screenshot 2024-06-19 at 4.53.39 PM](https://canada1.discourse-cdn.com/palantir/original/1X/c62a408a2b9beb89de29fb1daa8e3df921d3684e.png)

Note that this configuration applies to all users for the Slate, so to enter the Slate in edit mode, you’ll need to access it from Compass (right-click → Actions → Edit) or modify the URL “/workspace/slate/app/…” to “/workspace/slate/**edit**/app/…”.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-09T20:26:10.582Z updated=2024-10-09T20:26:10.582Z -->

Just FYI, as of Oct 9, 2024, Slate’s settings cogwheel is now on the **bottom left** of the edit page.
