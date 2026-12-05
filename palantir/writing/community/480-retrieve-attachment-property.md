---
title: "Retrieve Attachment Property"
source_url: "https://community.palantir.com/t/480"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "03da5a7f2c83c4e56f28a80f182a78fd0cd69921e72b032a7fae8c83e3509d4d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Retrieve Attachment Property

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T21:49:49.206Z updated=2024-06-20T21:49:49.206Z -->

Is there a way to retrieve the uploaded attachment linked to an object from a dataset in a python transform? I notice the stored attachment on upload is just a string of some rid (e.g. `ri.attachments.main.attachment.f9f175bd-8143-4b8d-b972-abc298d85cc7 `).

I can see the actual attachment in Object explorer, but I need to do logic with it in transforms.

is there a way I can fetch the attachment with the rid in a python transform? Something like:

```
attachments = retrieve_attachment(df["attachment"])
... #do stuff w/ attachments

```

Note: the attachments are excel files and/or csv files.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-21T07:37:06.842Z updated=2024-06-21T07:37:06.842Z -->

Hello,

This can be achieved using the [Get attachment content API](https://www.palantir.com/docs/foundry/api/ontology-resources/attachments/get-attachment-content/) within an [external transform](https://www.palantir.com/docs/foundry/data-integration/external-transforms/).

It is not possible, to my knowledge, to directly obtain the attachment content from the dataset.
