---
title: "Can I create users manually for temporary access or demos?"
source_url: "https://community.palantir.com/t/1075"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a63bd4325b8a935474976005415d3d586e7e0be549d3c5d9e3b5690235fee6ca"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Can I create users manually for temporary access or demos?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-20T12:25:43.201Z updated=2024-08-20T12:25:43.201Z -->

I want to onboard a few users which are not employees of my company on my Foundry enrollment, so that they can see some demo and poke around by themselves to show them the product we built for them.

Building an integration with their own SAML/IDP would be too heavy for this purpose, as this is only intended to be temporary (for example, a few days just to showcase a use-case or workflow).

How can I create such temporary accounts ? How can I let those users login with those accounts ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-20T12:44:41.507Z updated=2024-08-20T14:36:42.770Z -->

Internal realm users are almost universally disabled following Palantir Information Security best practises. The best approach currently is to give the users accounts in CentralAuth ([docs](https://www.palantir.com/docs/foundry/security/single-sign-on-security/#central-auth)). (This will be the case until the Palantir-developed self-service user directory is available for general use). Unfortunately, getting users CentralAuth accounts must be done by Palantir and is not self-service.
