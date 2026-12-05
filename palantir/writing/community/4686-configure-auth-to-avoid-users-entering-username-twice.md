---
title: "Configure Auth to avoid users entering username twice"
source_url: "https://community.palantir.com/t/4686"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dbc0f082e1c46384357d262af110570bd65d95e1e72b63739c5ca1564399b422"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Configure Auth to avoid users entering username twice

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-04T13:09:19.077Z updated=2025-08-04T13:09:19.077Z -->

Hi,

When users log in to my Foundry instance, they are prompted to enter their e-mail address. That will then redirect them to one of two configured IdP’s, based on their email address - and in the vast majority of cases that will be Entra.

Once there, they are prompted to enter their e-mail address again.

Is it possible to configure things such that we either:

1. pass the email entered on the Foundry login form to Entra so it’s prefilled?, or

2. have the Foundry login form not request an email field, but instead show a dropdown to select the IdP, and a button that takes the user there for them to enter their e-mail address?
