---
title: "Authentication Providers Domain Name Case Sensitivity"
source_url: "https://community.palantir.com/t/1250"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "db1529cc10d76c76003c33a501425fa78b3c7a0ec69cf4583fcc046f0e165684"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Authentication Providers Domain Name Case Sensitivity

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-10T10:55:54.040Z updated=2024-09-10T12:22:54.498Z -->

I noticed some of my users were struggling to log in occasionally and receiving the error message

[![Screenshot 2024-09-10 114248](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c5b4c2cc154bdd1e5347e18cd082715f6c4b66fb_2_690x214.png)Screenshot 2024-09-10 114248857×266 10.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c5b4c2cc154bdd1e5347e18cd082715f6c4b66fb.png)

> Login Error:

Login failed as a suitable authentication provider could not be located. Please contact your administrator for further assistance.

After some poking around I found that the email domains defined in authentication providers are case sensitive:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/6/692e0dca15e146538e512f7e94a258060b95a16a.png)image711×356 29.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/692e0dca15e146538e512f7e94a258060b95a16a.png)

But that they mention you can use regular expressions instead, so I worked out you can use the following regular expression to make it case insensitive instead:

> (?i)@gmail\.com

![image](https://canada1.discourse-cdn.com/palantir/original/2X/e/eff9b7d7a407f86cdc5589fb0a274dd14803b6e2.png)
