---
title: "Conditional Build Criteria for a data connection"
source_url: "https://community.palantir.com/t/4756"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b491d4cc56a231bc89f1516c51261ff8f842282cac5e8b84ad4b48ce6728c086"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Conditional Build Criteria for a data connection

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-12T19:22:11.057Z updated=2025-08-12T19:22:11.057Z -->

Is there a way to set up conditional build criteria for a data connection? The goal is to fail a build if the previous dataset build has more rows. I currently have a dataset input into pipeline builder, and this dataset should only be updated if the build has as many or more rows as the previous build.

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-12T20:49:22.990Z updated=2025-08-12T20:49:22.990Z -->

In pipeline builder, you can set expectations on an output that will fail the build if the number of rows changes. We do not control upstream data, so you wouldn’t be able to configure this on a pipeline input basis.
