---
title: "Issue with source based external transform in code repo This web site is designed for the current versions of Microsoft Edge, Google Chrome, Mozilla Firefox, or Safari"
source_url: "https://community.palantir.com/t/4698"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f38c72842b5638b9f907ea53fb6e98a6b89134a6a63d02c5f3b65f2904554018"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Issue with source based external transform in code repo This web site is designed for the current versions of Microsoft Edge, Google Chrome, Mozilla Firefox, or Safari

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-05T21:19:57.776Z updated=2025-08-05T21:19:57.776Z -->

I do not know what is going on under the hood, but when I use a source based connection in code repostiories and hit a public website to get data I get blocked with “You are using an unsupported browser. This web site is designed for the current versions of Microsoft Edge, Google Chrome, Mozilla Firefox, or Safari.” whereas if I use legacy transforms it works properly. I am using these headers in the source based connection`  {         "User-Agent": (             "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "             "AppleWebKit/537.36 (KHTML, like Gecko) "             "Chrome/124.0.0.0 Safari/537.36"         ),         "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",         "Accept-Language": "en-US,en;q=0.5",         "Accept-Encoding": "gzip, deflate, br",         "Connection": "keep-alive",         "Upgrade-Insecure-Requests": "1",     }`
