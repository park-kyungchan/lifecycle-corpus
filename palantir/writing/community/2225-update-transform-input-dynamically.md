---
title: "Update transform input dynamically"
source_url: "https://community.palantir.com/t/2225"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a013f703e83a566664d3c8ca4f3f3785a1cb30a371a6af40ad8fe22fa724aaed"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Update transform input dynamically

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-16T15:30:01.101Z updated=2024-12-16T15:30:01.101Z -->

I am trying to change a transform input to include all the datasets in a given folder. i figured out that the dataset rids for a given folder can be fetched via an compass API but was wondering what the best way for me to update this in a transform would be.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-16T16:39:24.444Z updated=2024-12-16T16:39:24.444Z -->

Chiming in from the Pipeline Builder side-- we currently don’t support dynamic # of inputs so code repos would be your best bet here

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-12-17T02:52:37.758Z updated=2024-12-17T02:52:37.758Z -->

The use-case is a user uploading csv files manually and automatically running transforms on the dataset + all the existing datasets combined. looking at using Attachments in an Action to have users upload the .csvs right now!
