---
title: "How can I send arbitrary documents as attachments with emails/notifications from Foundry?"
source_url: "https://community.palantir.com/t/3733"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "44d4c68efdec38efeab3eb18917e48f9c2728d8bc27fad9a63653fb3a9145b3c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I send arbitrary documents as attachments with emails/notifications from Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-30T16:44:26.222Z updated=2025-04-30T16:44:26.222Z -->

We’re looking to be able to said emails via Foundry to users with document(s) attached.

The notification service seemed like the obvious choice, but not sure if this is possible with the API exposed in [functions](https://www.palantir.com/docs/foundry/functions/configure-notifications/).

Automate seems to have the ability to attach notepad documents with notification effects, but this doesn’t seem dynamically configurable and also doesn’t support *any* document type e.g. word, PDF.

Any ideas? Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-30T16:50:55.879Z updated=2025-04-30T16:50:55.879Z -->

If you attach a file to the object triggering the Automate, you can attach the file in the email notification:

[![Screenshot 2025-04-30 at 12.48.34 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/32c1e5719629edaa080e18d22e8a8c6660c08bbc_2_690x235.png)Screenshot 2025-04-30 at 12.48.34 PM1354×462 24.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/32c1e5719629edaa080e18d22e8a8c6660c08bbc.png)

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-07-01T12:45:28.045Z updated=2026-07-01T12:45:28.045Z -->

See https://community.palantir.com/t/is-it-possible-to-send-xlsx-attachment-through-an-email-from-foundry/6237 as this also contained a response, same as the one of this thread but with more details for anyone seeking it !
