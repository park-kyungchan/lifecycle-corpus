---
title: "How can I edit the default value of a Static Object Set?"
source_url: "https://community.palantir.com/t/952"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2e5928b4eaac91c374bc1a15f6b12a5e52cfade3f2e37bd609f44058438c4425"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I edit the default value of a Static Object Set?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-07T06:41:41.722Z updated=2024-08-07T06:41:41.722Z -->

I created a Workshop application with multiple variables and clicked “Save with current variable values as default”.

Now I want to flush those default values, as I don’t want them anymore (e.g. I clicked by mistake, I no longer want a default value, …)

How can I empty or flush those default values ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-07T14:16:25.342Z updated=2024-08-07T14:16:25.342Z -->

Hi @user,

In Workshop you can use the Event to “Reset ____ variable” on a button group to reset the desired variable values, you can add as many events as you want to a button to do this with the variables you want to reset!

See an example configuration in the attached screenshot

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/32442c75d3eab6c98a0e0d0e237b6de18718cda8_2_213x500.png)image650×1524 66.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/32442c75d3eab6c98a0e0d0e237b6de18718cda8.png)
