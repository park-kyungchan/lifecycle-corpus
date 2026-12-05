---
title: "Limits on file attachments to Objects (size or quantity)"
source_url: "https://community.palantir.com/t/936"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b7d4f6cd4c5141c14434a92652f172629aa891d9037aa0b7bf12201e079daabb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Limits on file attachments to Objects (size or quantity)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-05T20:19:04.211Z updated=2024-08-05T20:19:04.211Z -->

Hi, there!

When adding a file attachment property to an Object, are there limits on any of the following?

- the size of individual files attached

- the number of files that can be attached to a single Object (either through separate properties *or* through an array of file attachments)

- the cumulative file size across all attached files

Thank you!

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-08-06T14:05:00.720Z updated=2024-08-06T14:09:25.695Z -->

@user Mediaset have a limit of 10k items only in batch mode. They don’t have a limit in stream mode.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f9e8e50526e158bf92a987b2ec853c4b7bda4d1f_2_690x165.png)image1065×255 18.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f9e8e50526e158bf92a987b2ec853c4b7bda4d1f.png)

For attachments, the limits are documented [there](https://www.palantir.com/docs/foundry/action-types/upload-attachments/#architecture-and-limits).

As of August 2024: 200 MB, one attachment can be linked to 10 objects in its lifetime. Attachments not linked to objects are eventually automatically deleted.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-06T15:32:13.227Z updated=2024-08-06T15:32:13.227Z -->

To clarify, is the 200 MB size limit per attachment? Or is that a total cap across all attachments linked to an object?

Is there a limit to the number of attachments a single *object* can have? (the converse of the 10 object link limit mentioned in the docs)
