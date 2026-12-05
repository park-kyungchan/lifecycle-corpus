---
title: "Daylight Savings Time"
source_url: "https://community.palantir.com/t/253"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "781e31d2e350437a2ebc9334ff94b2c31777bf621bec71ad01cc5104234b1425"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Daylight Savings Time

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-21T21:22:00.910Z updated=2024-05-21T21:22:00.910Z -->

Hey team - wondering what the best method is to cast times in pipeline builder from a static timezone (UTC) to local timezones based on another column?

Was thinking to use the convert from UTC board - Does that handle daylight savings?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-21T21:32:46.692Z updated=2024-05-21T21:32:46.692Z -->

You’ve got the right board, it will convert the time based on the provided time zone. This is daylight savings aware - so you’ll want to make sure you get the right timezone as different locations may observe daylight savings time differently.

If you do not want daylight savings to be taken into account, you can use the Timestamp Add board with a time zone offset.
