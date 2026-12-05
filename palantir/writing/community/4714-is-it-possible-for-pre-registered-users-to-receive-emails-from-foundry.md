---
title: "Is it possible for pre-registered users to receive emails from Foundry?"
source_url: "https://community.palantir.com/t/4714"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e4515081e3970c0070928739e88766f4184f10b06d4e1ab5896174e348cc3b7b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Is it possible for pre-registered users to receive emails from Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-08-08T06:48:19.981Z updated=2025-08-08T06:48:19.981Z -->

I have users that are first time users, who never connected to Foundry.

They need to receive a notification inviting them to connect to Foundry (for example to access a dashboard where they need to perform an Action on an Object, to make a decision).

Is it possible to send an email to those users even before their first login ? If not via standard notification, is there a better way ?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-08-08T11:53:56.101Z updated=2025-08-08T12:20:01.713Z -->

Thanks for your answer !

I just tested, and indeed pre-registered users can receive emails. For example, creating an action which only triggers a notification with a hardcoded user and payload, will be received if the user is pre-registered.

This is more tricky for other workflows: given a pre-registered user likely doesn’t have group accesses, etc. it then doesn’t have access to resources, which is a pre-requisite so that they can receive notifications from automate, etc.

See [https://www.palantir.com/docs/foundry/action-types/notifications#required-data-access-for-recipients](https://www.palantir.com/docs/foundry/action-types/notifications#required-data-access-for-recipients) for action, namely “Users may only receive notifications containing data which they are allowed to view.”

See [https://www.palantir.com/docs/foundry/automate/effect-notification#recipients](https://www.palantir.com/docs/foundry/automate/effect-notification#recipients) for automate, namely “To be eligible to receive notifications from an automation, recipients require at least Viewer permission on the automation. This is required for both static and dynamic recipients.”

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-08-08T12:15:52.504Z updated=2025-08-08T12:15:52.504Z -->

That’s .. totally fair ! Indeed !
