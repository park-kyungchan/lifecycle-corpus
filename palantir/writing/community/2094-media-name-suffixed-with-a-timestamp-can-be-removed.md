---
title: "Media name suffixed with a timestamp - Can be removed?"
source_url: "https://community.palantir.com/t/2094"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6c5176478ba5d1b56ceb978a843bd09b31303e16330d7c21574032400c36a64e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Media name suffixed with a timestamp - Can be removed?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-04T13:35:17.698Z updated=2024-12-04T13:35:17.698Z -->

When I’m uploading a media via an Action, the media name get prefixed/suffixed with a timestamp.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/368649c5ac14e0f25db3cd736f27e0f4e841d423.png)image237×242 26.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/368649c5ac14e0f25db3cd736f27e0f4e841d423.png)

Is there a way to control this behavior ? Is there a way to even avoid this behavior ? What happens in case there are name conflicts ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-05T12:09:05.278Z updated=2024-12-05T12:09:05.278Z -->

Hi Vincent,

All media items in a media set have a path (essentially the file name) and these must be unique. If you upload a file with the same name as an existing media item, then the paths would be the same, and the existing media item would be overwritten with the new one. As a result, we include the timestamp in the path when uploading a media item via an action to ensure that files are unique and won’t overwrite other files in the media set.

There is no way to configure this, but we are looking at how we make the user experience with paths better.

If you’re using the path for an object property, you could split the string by the ‘-’ character and then use the original file name for eg. the title property, but this couldn’t be used for the primary key, as it wouldn’t necessarily be unique anymore.
