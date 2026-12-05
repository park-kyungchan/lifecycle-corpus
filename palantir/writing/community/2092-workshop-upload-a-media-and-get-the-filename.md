---
title: "Workshop - Upload a media and get the filename?"
source_url: "https://community.palantir.com/t/2092"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "763e80e8240c9b492a84f3fda8243d29398a30f8282946bee6e6173a487c3de8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Workshop - Upload a media and get the filename?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-04T12:06:50.797Z updated=2024-12-04T12:06:50.797Z -->

I would like users to upload a media to a mediaset, but I would like to fetch the filename on the fly to create an object or display it in the Workshop UI until it get processed.

How can I get the filename of a media uploaded (currently, via the media uploader Widget) in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-04T12:13:07.047Z updated=2024-12-04T12:13:07.047Z -->

The best way to do this would be to write a function that accesses the metadata of the media item, and then retrieves the path (ie. the filename). You could do this in a variable, which you then pass to an action when creating the object.

However, the recommended approach here would be to use a function-backed action. This would allow a user to upload a file using the file picker interface, and then the function will then run using this uploaded file. This feature is currently still in progress, but should be available by next week ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)
