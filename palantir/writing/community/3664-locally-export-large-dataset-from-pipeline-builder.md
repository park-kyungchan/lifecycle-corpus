---
title: "Locally Export Large Dataset from Pipeline Builder"
source_url: "https://community.palantir.com/t/3664"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d955c605ee7f3e1accb8a830b6d86173a06c212264762b463621c63e4a4a321b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=None admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Locally Export Large Dataset from Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-24T18:29:57.935Z updated=2025-04-24T18:29:57.935Z -->

I have a 13 million row output dataset that I need to be able to be download locally. I tried setting the dataset write format as parquet, but I’m not exactly sure what that does. Does anyone have any advice?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-24T18:41:38.043Z updated=2025-04-24T18:43:34.987Z -->

Hey there! Parquet is an open source data format used by spark! You can check out the apache docs for more details (looks like I can’t post links, but a quick google search will get you there).

Are you experiencing a specific issue with downloading data from the dataset? If you have too many files, you can try running a “coalesce” down to 2 or 3 to reduce the number of files you have to download.

And in general you can download the files in a dataset by navigating to the dataset view of the output, then “details → files → download”

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-24T19:07:02.820Z updated=2025-04-24T19:07:02.820Z -->

I wasn’t aware of the last point - downloading directly rather than converting to CSV. Thanks!
