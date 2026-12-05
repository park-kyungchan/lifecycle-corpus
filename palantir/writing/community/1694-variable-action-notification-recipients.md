---
title: "Variable Action Notification Recipients"
source_url: "https://community.palantir.com/t/1694"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "303be0a576b2ba9a0de672ac52a65636497358a71dcda8a3825d916dbcf244d2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Variable Action Notification Recipients

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T15:52:01.543Z updated=2024-10-30T15:52:01.543Z -->

I am making a notification effect action where an automation triggers the send of the notification. The challenge is, I need to make the recipient list variable based off of object properties. I solved for this in the past by making the group inbox emails they gave me their own users, which was pretty straightforward although cumbersome to store those User ID values in an override block property in the action form. However, now they want me to also have it variably send to groups that have users within them, too, that aren’t group inboxes I can just make their own users. I.e. GroupA has Kelsey, Michael, and Shane, so if object property = A, send to all people under Group A as well as a group inbox called [Amaintenance@client.com](mailto:Amaintenance@client.com) stored as its own user, a-maintenance. How would I go about doing this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T18:09:51.854Z updated=2024-10-30T18:09:51.854Z -->

Going to go ahead and make nested recipient groups in user settings instead that include those user IDs and other groups, and then use those group IDs in the override property block
