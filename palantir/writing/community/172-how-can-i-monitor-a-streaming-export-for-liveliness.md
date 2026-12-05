---
title: "How can I monitor a streaming export for liveliness?"
source_url: "https://community.palantir.com/t/172"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fdba8d7060216c248577fd6cf6f4127d4039825d5b27125a250626ecdcbe9b83"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I monitor a streaming export for liveliness?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-29T20:44:20.868Z updated=2024-04-29T20:44:20.868Z -->

After doing some calculations in a streaming transform, I want to export the results back to a kafka cluster. I have a streaming export set up and I want to set up health checks for the export.

I can monitor the stream that feeds the export, how I can I monitor the export itself? I’d like to ensure that the export is always active and there are an expected number of records / minute flowing through the export.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-02T14:30:33.366Z updated=2024-05-02T14:30:33.366Z -->

Hi! This feature is being prioritized. We will reach out once it is generally available.

Out of curiosity – how would you configure this alert? For example, “alert if less than 100 records are flowing through in the last 1 minute”.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-02T14:42:51.635Z updated=2024-05-02T14:42:51.635Z -->

Hi @user for streaming exports I think the best measurement would be lag. i.e. “Alert if there are more than X records in the source stream that have not been exported” or “Alert if there are records in the source stream that are X minutes old that have not been exported”
