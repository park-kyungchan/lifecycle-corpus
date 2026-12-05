---
title: "Okta SAML Integration - How to import groups?"
source_url: "https://community.palantir.com/t/387"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0dc595544099c0fc1ce16305ee671dedaf4a766cf7afd15d430fefa703fe8174"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Okta SAML Integration - How to import groups?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-07T12:55:48.646Z updated=2024-06-07T12:55:48.646Z -->

I’m integrating with an Okta IDP but when I try to load the groups by ticking " Import user groups from the identity provider" from this identity provider, I see that “Organization assignment must be managed in Control panel to import group”.

Where is that setting ? How can I import group from this identity provider ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-07T13:05:02.471Z updated=2024-06-07T13:05:30.513Z -->

You need to go in the “Authentication > Okta” page in Control Panel and click on “Configure” button in “Organization assignment”.

From there, you can “Import user groups from the identity provider”.
