---
title: "Permissions required for export of contour dashboard to PDF"
source_url: "https://community.palantir.com/t/177"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dbce87e5a317f4caa782e86fe4d6d8d28dc8c64c85f7b86a307370f78018cbeb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Permissions required for export of contour dashboard to PDF

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-01T08:10:34.614Z updated=2024-05-01T08:10:34.614Z -->

What set of operations are required to export a contour dashboard to PDF?

Is it only contour:export-dashboard-data or are there dependencies on having certain operations on the backing datasets too?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-01T14:43:04.687Z updated=2024-05-01T14:43:04.687Z -->

Users should be able to download a contour dashboard as pdf as long as they have read permissions on the dashboard and underlying datasets (if they can see the dashboard data they can probably export it)

I believe the specific operations are “export-dashboard-data” and “export-data”
