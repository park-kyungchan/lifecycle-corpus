---
title: "Pipeline Builder: Cast string to date with calendar weeks"
source_url: "https://community.palantir.com/t/418"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "87b02f327ff4f381151e395af1ce7410a449cf27a5a19fc0a038b1c12865e14e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline Builder: Cast string to date with calendar weeks

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-12T08:26:46.657Z updated=2024-06-12T08:26:46.657Z -->

I have a string column e.g. 2024-32 indicating that it is the 32nd calendar week of 2024. Can I use the Cast to Date transformation in pipeline builder? In common programming languages the letters “V” or “w” are used to indicate calendar weeks in date formats e.g. “yyyy-ww” but this doesn’t seem to be supported. Is there an alternative?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-12T17:06:47.290Z updated=2024-06-12T17:06:47.290Z -->

Hey @user until it’s supported I think you would need to convert it by taking the week and multiplying by 0.23 (one week = ~0.23 months) to get which month that week falls in and either estimate the day or if you’re okay with month and year converting to a date using yyyy-mm
