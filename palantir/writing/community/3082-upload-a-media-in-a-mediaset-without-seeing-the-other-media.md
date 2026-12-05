---
title: "Upload a media in a mediaset without seeing the other media?"
source_url: "https://community.palantir.com/t/3082"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7cff24bd931ea586615d021a8574162762b761e603ddb8cc75d0142817b9b4c4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Upload a media in a mediaset without seeing the other media?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-06T14:18:17.744Z updated=2025-03-06T14:18:17.744Z -->

I have a mediaset, and I have multiple users using one application to upload new media (PDFs) into this mediaset.

Specific users should be able to see specific PDFs. All users should **not** see all PDFs.

To my understanding:

- I can upload media to a mediaset via Action. As a user, I need to have `mio:write-media-set` to be able to upload a file to a mediaset (which is happening in the background).

- To see the content of a mediaset, I can be viewer on the mediaset (`mio:read-media-set`)

- To see a particular media, I don’t need to be viewer on the mediaset, but it is sufficient to be viewer on the object that contains the media-reference, which is backed by a restricted view.

As the Editor/Owner role grant `mio:write-media-set` and `mio:read-media-set` together, it seems like a user can’t upload new media without seeing all the existing ones.

Hence, questions:

- How can a user upload new media without being granted editor/owner on the mediaset ?

- Is the rest of the above correct ? (in particular the “restricted viewer” part)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-06T14:26:29.920Z updated=2025-03-06T14:26:29.920Z -->

If you set up restricted views on a dataset with a media reference column, users can see the media items as per the policy defined by the RV.

If you want them to be able to upload/write to the media set, they will need the `mio:write-media-set` and `mio:read-media-set-metadata` operations. You could define a custom role that contains those two operations (instead of `mio:read-media-set`). They won’t see the existing media items in this case.

Hope this helps!

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-03-06T14:29:11.065Z updated=2025-03-06T14:29:11.065Z -->

Make sense. I was trying to evaluate if there is a solution that avoids a custom role, but seems there is none at the moment, at least. ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=13)

Thanks for the reply !

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-03-06T14:32:28.416Z updated=2025-03-06T14:32:28.416Z -->

> How can a user upload new media without being granted editor/owner on the mediaset ?

Currently, you would need to create a custom role with the `mio:write-media-set` and `mio:read-media-set-metadata` operations. You would then need to grant your users that role on the media set itself. We are looking into a way for this to be managed via submission criteria instead, but that is very far away.

> Is the rest of the above correct ? (in particular the “restricted viewer” part)

The rest is correct, except for the fact that users will also need the `mio:read-media-set-metadata` operation for them to be able to upload files properly. The other requirement is that users will need Viewer permissions on the Restricted View, otherwise the upload will fail.
