---
title: "How to show action submit success message in Slate?"
source_url: "https://community.palantir.com/t/1098"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ccc4b68ba207ec3c376c32bdbf7ed73a3c7e4a2d60a59bb7b86142a7611f315f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to show action submit success message in Slate?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-21T15:06:37.116Z updated=2024-08-21T15:06:37.116Z -->

I have a “submit” button in my slate app. I’d like a pop-up message that tells me that my submit action is completed successfully, similar to how it’s done in Workshop. Is that possible?

Currently, when I click submit - nothing happens, while in fact the data have been submitted.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-21T16:41:42.198Z updated=2024-08-21T16:41:42.198Z -->

You could use the [toast widget](https://www.palantir.com/docs/foundry/slate/widgets-visualization/#toast) and display it on action success

[![Screenshot 2024-08-21 at 17.39.34](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/10a3ba76b510a9fa2a2b8a18952e4ae0ebf9550b_2_690x130.png)Screenshot 2024-08-21 at 17.39.341102×208 11.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/10a3ba76b510a9fa2a2b8a18952e4ae0ebf9550b.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-21T16:41:45.265Z updated=2024-08-21T16:41:45.265Z -->

You can use an event/action pair to trigger a dialog to open.

As an example, if you have button widget called `w_button_1` that you click to submit your action, and a dialog widget called `w_toast_1` that can show a message, you can use the event `w_button_1.click` to trigger the action `w_toast_1.open` to show that dialog popping up.
