---
title: "Consumption from External BI Tools (PowerBI/Tableau etc)"
source_url: "https://community.palantir.com/t/3084"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fb0e1ba4c8784027780d016a262231967f261e44f858f8a83352848544d9351c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Consumption from External BI Tools (PowerBI/Tableau etc)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-06T14:32:39.006Z updated=2025-03-06T14:32:39.006Z -->

How does compute usage from Foundry SQL Server appear in terms of consumption?

I assume the compute seconds used by the calls are billed somehow, but what ‘source’ will this show up under in Resource Management Application? I know this uses the contour interactive module in the background, so will it show up as from Contour?

Is there a formula for this somewhere? There is currently nothing mentioned in [the usage types documentation](https://www.palantir.com/docs/foundry/resource-management/usage-types/)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-07T17:15:18.091Z updated=2025-03-07T17:15:18.091Z -->

Currently, the associated compute usage will be attributed to the source of `Contour` within Resource Management.
