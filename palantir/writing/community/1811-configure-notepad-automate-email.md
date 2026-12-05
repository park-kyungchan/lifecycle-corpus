---
title: "Configure Notepad -> Automate Email"
source_url: "https://community.palantir.com/t/1811"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bec9de812aa0215237cdb7534f40e0241955f6e67f66c873e9efffa5c6da416e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Configure Notepad -> Automate Email

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-08T15:24:57.234Z updated=2024-11-08T15:24:57.234Z -->

What degree of fidelity do we have over customizing the body of the email that gets sent from Automate with a Notepad PDF attached?

I’d like to remove the view button or have it redirect to the notepad, if possible. Having the view button take users to automate is confusing to them (they don’t know - or need to know - what automate is).

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-08T18:20:28.727Z updated=2024-11-08T18:20:28.727Z -->

Hi @user , you can customize the button text and URL in the **Url Link** section. If you select the Notepad document as the link resource, then the button will redirect to Notepad instead of Automate.

[![url_link](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/190f11e81b0f1022bb0a50731804ea8ed7ce25aa_2_400x375.png)url_link1470×1376 127 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/190f11e81b0f1022bb0a50731804ea8ed7ce25aa.png)

If you’re using a Function-generated notification, then the link can be added as part of the Function directly though `.addRidLink` (with the Notepad RID in form `ri.notepad.main.notepad.00000000-0000-0000-0000-00000000`) or `addUrlLink` (with a link to the Notepad document) on the `emailNotificationContent` (see [notification Function reference](https://www.palantir.com/docs/foundry/functions/input-output-types/#notifications)).

```
Notification.builder()
    .shortNotification(ShortNotification.builder()
        .heading("Heading")
        .content("Content")
        .build())
    .emailNotificationContent(EmailNotificationContent.builder()
        .subject("Subject")
        .body("Body")
        .addRidLink(
            "label", 
            "ri.notepad.main.notepad.00000000-0000-0000-0000-00000000"
        )
        .build())
    .build();

```

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-10-08T13:20:33.707Z updated=2025-10-08T13:20:33.707Z -->

What about a way to completely remove the button? The notepad doc I’ve set up is live and is set to go out at a specific point in the day to capture EOD metrics. If users were to go to the notepad itself at other points in time the data would not match what they are seeing in the PDF.
