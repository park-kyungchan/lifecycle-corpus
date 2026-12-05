---
title: "Slack Date Range Picker Shortcut Future Date"
source_url: "https://community.palantir.com/t/290"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c98a2d44831b203791b62d4c9d13ad6f61ca83141a1e0de2e690b015bbc78707"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Slack Date Range Picker Shortcut Future Date

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-30T20:42:28.150Z updated=2024-05-30T20:42:28.150Z -->

Is it possible to create shortcuts for the slate date range picker widget that are in the future relative to the current day (e.g. tomorrow, next week, next month)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-30T20:57:03.220Z updated=2024-05-30T20:57:03.220Z -->

Yes, it is possible to create relative shortcuts for the date range picker widget.

In the Date range Picker widget editor:

1. Enable shortcuts by checking `Shortcuts enabled`

2. Specify the desired range under `Ranges`

3. Specify the desired label for the range under `Labels`

To create relative dates for the ranges, you could create Functions that return the relative dates that are provided to the Range input via Handlers.

For example, check out this configuration:

[![Screenshot 2024-05-30 at 1.55.49 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/a01576132fe98487d6b18dd8dcd70a6e748806f5_2_560x500.png)Screenshot 2024-05-30 at 1.55.49 PM774×690 58 KB](https://canada1.discourse-cdn.com/palantir/original/1X/a01576132fe98487d6b18dd8dcd70a6e748806f5.png)
