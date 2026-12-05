---
title: "Action, Mediaset and Functions - How can I send an email with an attachment dynamically uploaded by a user?"
source_url: "https://community.palantir.com/t/2880"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e97927746c5d50eeaf58b51d2eef5cc1d1a508234a2ab4ffe07445ee32cef20f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Action, Mediaset and Functions - How can I send an email with an attachment dynamically uploaded by a user?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-13T13:19:30.497Z updated=2025-02-13T13:19:30.497Z -->

I want to send emails to an SMTP server via API call, with attachments (like PDFs, XLSx, etc.).

I already have a function that sends emails to this SMTP Server. This function is a python function on Object.

This function can be called via an Action, so that a user is in front of a Workshop application can click a button, and get the action to trigger, which triggers the function which sends the email and edit the Ontology to store whatever was sent.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/25cc9ab424f2c896925d4499256b8e6d75e426d7_2_690x245.png)image1451×516 59.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/25cc9ab424f2c896925d4499256b8e6d75e426d7.png)

Now I want to support the same flow, but with attachments for my emails.

What I’m looking to clarify:

- In Action, I can specify an input “media reference”, so I can upload a media directly in my action. Where is this media stored ? In a mediaset ? in a dataset ? temporarily ?

- In Function, I need to access the media so that I can send it to the API. Can I read a file from a media reference in a **python** function ? (I see some docs about [attachments reading](https://www.palantir.com/docs/foundry/functions/python-attachments) but not media) Does it needs to be stored in a mediaset ? In a dataset ?

- In my Data connection, I assume I will just pass the file in the body of the webhook or handle it directly in my python function. Is there an example of such configuration somewhere ? How does it relates to the media/dataset stories above ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-14T11:59:56.214Z updated=2025-02-14T11:59:56.214Z -->

Hi Vincent,

When you have a ‘media reference’ parameter in an action form, the media will be uploaded to the media set that backs that media reference property (as defined in the capabilities tab). If you have multiple media sets that back that property, the media set it is uploaded to is arbitrarily decided.

You can read a file from a media reference in a *typescript* function, but this isn’t fully supported yet in python functions. We hope this will be possible in the next few months. There’s a chance that you could use platform SDK endpoints in the meantime. The media would need to be stored in a media set for it to have a valid media reference.

I don’t believe we have an example configuration of passing the file in data connection. When you read a media file (from a media set) in a function, you will get the bytes of the file, so should be able to pass to an endpoint.

Hopefully this helps!

[user]

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-02-14T12:58:38.291Z updated=2025-02-14T12:58:38.291Z -->

And you refer to the “capabilities tab” of the action ? Correct ?

Because an Action might not be tied to one Object Type (e.g. I can have an action that just asks for one media as part of its form, but it’s not storing the media reference to an object at all)

To clarify: “uploaded to is arbitrarily decided” means “always the same, but we can’t know which one” or does that mean “randomly” (like, each time potentially different) ?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-02-14T16:42:53.082Z updated=2025-02-14T16:42:53.082Z -->

I’m referring to the capabilities tab which is in the Object type configuration. An action that specifically uploads to a media set will be tied to an object type. We currently don’t support media upload forms in function backed actions.

In terms of how the media set to upload to is decided, we technically choose the first media set that matches the schema type of the file uploaded, so this could be different if you have different file types. In the future, there should hopefully be functionality to define which media set you would like to upload to ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)
