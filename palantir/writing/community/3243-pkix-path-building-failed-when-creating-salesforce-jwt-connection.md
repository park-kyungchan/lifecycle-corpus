---
title: "PKIX path building failed when creating Salesforce JWT Connection"
source_url: "https://community.palantir.com/t/3243"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3e590c634cd1f23adb98eab60eca5a0ede24705d61875e57711582ebcbd6f484"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# PKIX path building failed when creating Salesforce JWT Connection

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-20T21:13:14.103Z updated=2025-03-20T21:13:14.103Z -->

We’ve followed the steps listed here https://www.palantir.com/docs/foundry/available-connectors/salesforce#jwt-token to setup a salesforce connector, however we keep hitting this error:

Cannot conclude ssl handshake. Cause: PKIX path building failed: sun.security.provider.certpath.SunCertPathBuilderException: unable to find valid certification path to requested target. (SQL state HY000)

We followed the steps to the dot, so unsure why it’s failing.

Do we need to remove the ------Start Certificate ------- and -----End Certificate------ from the self signed cert before encoding it with base 64?

Do we have to ssl sign the self signed cert?

We’ve been able to get the username and password method working, but it says it’s not recommended due to passing credentials back and forth, so would prefer to switch to the JWT method.
