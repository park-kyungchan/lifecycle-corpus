---
title: "Access to automation run history"
source_url: "https://community.palantir.com/t/934"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4847c0e1c1794c983f85d04160ec9371f2c1a7763a0bdd3418370de0bf4c7121"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Access to automation run history

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-05T18:05:22.970Z updated=2024-08-05T18:05:22.970Z -->

Is there a way to allow access to automation run history for more than just the automation owner?

This will be especially helpful for the following user groups:

1. Rest of the team to debug potential issues with automations and understand when they were last run

2. Platform admins/governance managers to be able to dig into especially expensive automations to understand if there are opportunities for optimization

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-20T19:36:14.431Z updated=2024-08-20T19:36:14.431Z -->

On the configuration settings, you should be able to add a list of Automate Administrators, who are able to be notified of failures and should be able to view the history.
