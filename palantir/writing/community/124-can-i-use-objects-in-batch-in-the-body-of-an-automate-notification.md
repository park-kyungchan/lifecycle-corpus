---
title: "Can I use \"objects in batch\" in the body of an Automate notification?"
source_url: "https://community.palantir.com/t/124"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cf2ccb567713036cea25c63acdff355dbb5996cf81733bee2190ed72e7e08903"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I use "objects in batch" in the body of an Automate notification?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-18T15:19:31.802Z updated=2024-04-18T15:32:32.742Z -->

I need to send out notifications 24 hours before an action must be complete.  In the batch history, I can see “objects in batch” that met the criteria for that notification.  Can I surface that object(s) to the user in the notification so that they immediately know what triggered the notification?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-22T12:51:10.498Z updated=2024-04-22T12:51:10.498Z -->

Yes, you can surface the object(s) that triggered the notification to the user. When batched execution is selected for an automation, the effect input exposed will be an object set that contains all objects that triggered the automation. This means you can include details from these objects in the notification sent to the user, allowing them to immediately know what triggered the notification. This is particularly useful when multiple objects trigger the object set condition at the same time, as the batched execution mode ensures the notification effect is executed once with an input containing all triggering objects.

[https://www.palantir.com/docs/foundry/automate/concept-execution-mode](https://www.palantir.com/docs/foundry/automate/concept-execution-mode) explains execution modes

[https://www.palantir.com/docs/foundry/automate/effect-notification/#use-condition-effect-inputs-and-recipient](https://www.palantir.com/docs/foundry/automate/effect-notification/#use-condition-effect-inputs-and-recipient) explains how you can input all the affected objects into a function-backed notification
