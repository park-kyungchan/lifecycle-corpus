---
title: "How to resolve iframe CSP directive issue"
source_url: "https://community.palantir.com/t/1695"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "752bdcf862f1373094cf56401e50ccc39949a53de613845b7e4716c53d285332"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to resolve iframe CSP directive issue

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-30T16:07:35.770Z updated=2024-10-30T16:07:35.770Z -->

I am attempting to debug why an iframe is not working in our workshop module. It has never worked, and I am uncertain whether the issue lies on our side or with the external source. I am encountering the following error:

```
Refused to frame <url> because it violates the following CSP directive: "frame-src 'self'".

```

We have already changed the Content Security Policy (CSP) in Control Panel to allow the given URL, but the issue persists. How can I resolve this CSP directive problem to get the iframe working?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-30T16:21:26.206Z updated=2024-10-30T16:21:26.206Z -->

Follow steps here: https://www.palantir.com/docs/foundry/administration/embed-foundry-externally/#embed-external-resources-in-foundry

Note that the Foundry workspace applies the user’s primary Organization’s CSP additions. If the workshop app is accessed by users of the Organization and guest users of the Organization, needs to be added to the CSP additions in Control Panel for both Organizations.
