---
title: "Updating mediasets from file system using syncs"
source_url: "https://community.palantir.com/t/196"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4e3439a5c898819adf2afd60b0b497652f75a7c1e9a0e5d5c3767cc00e4b8fe3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Updating mediasets from file system using syncs

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-03T13:36:00.813Z updated=2024-05-03T13:36:19.574Z -->

I need to process a set of PDFs for LLM workflows. The  PDFs are organized in a hierarchical folder structure. Can I sync all these to the same mediaset? I believe there are limits to how many media can exist in a mediaset, if so what is the best way to ingest these PDFs

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-03T14:34:58.394Z updated=2024-05-03T14:34:58.394Z -->

Yes, you can sync all of these to the same media set. The only requirement for items uploaded to a media set is that they must all conform to the same *schema*, in this case that is is that they are all PDFs.

The best way to get items into a media set is via data connection. There is some documentation [here](https://www.palantir.com/docs/foundry/data-connection/media-set-sync/) that should walk you through that.

There is no limit to the number of items that you can upload to a media set, but there is a limit of 10,000 items that can be uploaded within a single transaction. If you go the data connection route, this will be handled for you. If you end up implementing your own solution to upload items, then it’s something you will have to to be cognizant of.
