---
title: "Sort and Limit Functionality in Pipeline Builder"
source_url: "https://community.palantir.com/t/1346"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "49e07afc63604b115682587eb51eeadd949958b017c9c0b30823b0bc34a64885"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Sort and Limit Functionality in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-23T14:31:15.244Z updated=2024-09-23T14:31:15.244Z -->

Hi all,

Wondering if there’s any sort of “limit by top x rows by a certain column” functionality that exists in Pipeline Builder. In this case I’m specifically looking to sort and limit by a timestamp property.

I suppose a potential workaround is to find the timestamp representing the precise percentile of the rows that I must limit by and filter by that timestamp in order to yield the desired amount of rows. However, I don’t believe this is guaranteed to yield an exact number of rows, and this is a significant workaround.

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-23T14:40:29.047Z updated=2024-09-23T14:40:29.047Z -->

Hi there!

The closest thing we have in Pipeline Builder right now is to use the “Top rows” transform, where you can select columns to sort and partition by, and to select the top N rows for each partition.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5f4d9b2d089191d642b4e72c706e7cd3ef75f164_2_690x233.png)image991×336 15.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5f4d9b2d089191d642b4e72c706e7cd3ef75f164.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-23T14:47:05.706Z updated=2024-09-23T14:47:05.706Z -->

Thanks @user ! Looks like the solution in this case is to treat the entire input as a single partition. I’ll do this via a temporary column for the time being.
