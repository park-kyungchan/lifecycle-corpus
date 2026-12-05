---
title: "Can I send emails to users outside of Foundry?"
source_url: "https://community.palantir.com/t/131"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f391f2c44e7d8e8dd460e8028f6f13206d8b1d50002012cdedcf9d0ca223ab1f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can I send emails to users outside of Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-19T11:57:50.359Z updated=2024-04-19T11:58:11.348Z -->

I am able to send emails to Foundry users via Actions using Notifications.

But what do I do if the target email address does not belong to any Foundry user? For example a supplier or other external counterparty? I can’t select a custom email address in notification settings…

Is this possible somehow? Are there additional InfoSec considerations?

Would I have to modify the email allow list settings in Control Panel?

---

<!-- post 2 group=Palantirians admin=True moderator=False created=2024-04-22T12:41:32.954Z updated=2024-04-22T12:41:32.954Z -->

Foundry does not support sending emails to addresses not associated with registered Foundry users.

The way to do this would be to use an external email sending service (like Mailchimp - [https://mailchimp.com/developer/](https://mailchimp.com/developer/)) and [use](https://www.palantir.com/docs/foundry/action-types/webhooks/) [Webhooks](https://www.palantir.com/docs/foundry/data-connection/webhooks-setup/) for transactional email and [External Transforms](https://www.palantir.com/docs/foundry/data-integration/external-transforms/) for bulk email sending.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2026-09-22T10:39:05.631Z updated=2026-09-22T10:39:05.631Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/afd16231306c24c8e8d9b4330b77d713e90981c5_2_690x105.png)image1347×205 30.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/afd16231306c24c8e8d9b4330b77d713e90981c5.png)

See https://www.palantir.com/docs/foundry/data-connection/external-transforms

See https://www.palantir.com/docs/foundry/data-connection/webhooks-setup

See https://www.palantir.com/docs/foundry/data-connection/external-functions/
