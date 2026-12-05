---
title: "What does \"No Value\" do in the Normalize Column Names Pipeline Builder board"
source_url: "https://community.palantir.com/t/178"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "009910fcab8c89fb2d45e2c0f0b097fbab50b010de459e28857b87acbf3d2e0d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What does "No Value" do in the Normalize Column Names Pipeline Builder board

---

<!-- post 1 group=Palantirians admin=True moderator=False created=2024-05-01T12:03:06.636Z updated=2024-05-01T12:03:06.636Z -->

Normalize Column Names Pipeline Builder board has an option of No Value for “Remove Special Characters”. What does that do?

[![Screenshot 2024-05-01 at 12.59.41 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/6190d737ce2c8eac7afb11a36926f92abd118db0_2_690x128.png)Screenshot 2024-05-01 at 12.59.41 PM2002×374 28.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/6190d737ce2c8eac7afb11a36926f92abd118db0.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-01T12:24:01.590Z updated=2024-05-01T12:24:01.590Z -->

Hey, this will default to false (No value == Optional.empty()) but we can work to make this UX better since there is a default value.
