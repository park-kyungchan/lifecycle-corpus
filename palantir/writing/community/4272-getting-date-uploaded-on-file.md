---
title: "Getting date uploaded on file"
source_url: "https://community.palantir.com/t/4272"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6aa3075b376d7ffa6909d1cbd846360bef4091a518f18802d14d56b8a8847bbe"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Getting date uploaded on file

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-20T19:00:47.663Z updated=2025-06-20T19:00:47.663Z -->

Does anyone know if there is a way to find the date a file was uploaded in Foundry? Using _file_system.py I have only been able to obtain the date modified.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-06-20T20:20:01.378Z updated=2025-06-20T20:20:01.378Z -->

Thanks for your reply! I can’t preview the file since its unstructured data, but I was able to resolve this issue! I have a list of xlsx files that are ingested from sharepoint, and I could access the metadata through xml.etree.ElementTree!
